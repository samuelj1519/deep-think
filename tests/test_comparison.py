"""Offline paired comparisons on invented cases and receipts."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from trials import bench
from trials.compare import compare


def fixture(arms, tag, seed):
    problems = {f"x{i}{side}": f"prompt {i}{side}" for i in range(1, 6) for side in "ab"}
    protocol = dict(bench.LIMITS, jobs=2, version="test", seed=seed, skill=tag * 64)
    records, labels = [], {}
    for arm in arms:
        for case, question in problems.items():
            uid = f"{tag}-{arm}-{case}"
            row = bench.attempt(arm, question, lambda *_: dict(
                answer="answer", input=10, cached=2, output=1, tools=[]))
            records.append(dict(row, id=uid, case=case, arm=arm))
            labels[uid] = {"pass": True, "reason": "synthetic"}
    return dict(problems=problems, protocol=protocol, arms=arms, open=["x5"], records=records), labels


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        self.main, self.labels = fixture(["native", "short", "skill", "opponent"], "a", 4402)
        self.ablation, self.other = fixture(["skill"], "b", 4403)

    def test_cli_pairs_strict_closed_outcomes_including_missing_and_over_budget(self):
        self.labels["a-native-x1b"]["pass"] = False
        self.labels.pop("a-native-x2a")
        self.labels["a-skill-x5a"]["pass"] = False
        next(row for row in self.main["records"] if row["id"] == "a-skill-x3a")["status"] = "over_budget"
        with tempfile.TemporaryDirectory() as directory:
            files = []
            for data in (bench.seal(self.main), self.labels, bench.seal(self.ablation), self.other):
                path = Path(directory) / str(len(files))
                path.write_text(bench.dump(data), encoding="utf-8")
                files.append(path)
            cli = Path(__file__).resolve().parents[1] / "trials/compare.py"
            output = json.loads(subprocess.check_output([sys.executable, cli, *files], cwd=directory))
        scores, results = output["scores"], output["comparisons"]
        self.assertEqual(scores["skill"]["closed"]["raw_pairs"], 4)
        self.assertEqual(scores["skill"]["open"]["strict"], 0)
        self.assertEqual(scores["ablation"]["open"]["strict"], 1)
        self.assertEqual({k: v["net_pairs"] for k, v in results.items()}, {
            "skill_vs_native": 1, "skill_vs_short": -1, "skill_vs_opponent": -1,
            "skill_vs_ablation": -1, "opponent_vs_native": 2, "opponent_vs_short": 0,
        })
        result = results["skill_vs_native"]
        self.assertEqual(result["families"], {"x1": 1, "x2": 1, "x3": -1, "x4": 0})
        self.assertEqual((result["wins"], result["losses"], result["ties"]), (2, 1, 1))
        self.assertEqual(result["rate_diff"], 0.25)
        self.assertEqual(result["leave_one_out_range"], [0, 2 / 3])
        self.assertEqual(output["closed_successes"]["skill"], ["x1", "x2", "x4"])

    def report(self):
        return compare(bench.seal(self.main), self.labels, bench.seal(self.ablation), self.other)

    def test_absent_record_keeps_its_family_and_singleton_has_no_leave_one_out(self):
        self.ablation["records"].pop(0)
        self.other.pop("b-skill-x1a")
        for run in (self.main, self.ablation):
            run["open"].extend(["x2", "x3", "x4"])
        result = self.report()["comparisons"]["skill_vs_ablation"]
        self.assertEqual(result["families"], {"x1": 1})
        self.assertIsNone(result["leave_one_out_range"])
        for run in (self.main, self.ablation):
            run["open"].append("x1")
        with self.assertRaisesRegex(ValueError, "no closed"):
            self.report()

    def test_exact_intervals_at_zero_and_all_wins_and_an_interior_count(self):
        for label in self.other.values():
            label["pass"] = False
        results = self.report()["comparisons"]
        lower, upper = results["skill_vs_ablation"]["conservative_95"]
        self.assertAlmostEqual(lower, 2 * 0.0125 ** 0.25 - 1)
        self.assertEqual(upper, 1)
        self.assertLess(lower, 0)
        for run in (self.main, self.ablation):
            run["open"].extend(["x3", "x4"])
        self.labels["a-skill-x1a"]["pass"] = False
        self.labels["a-short-x2b"]["pass"] = False
        lower, upper = self.report()["comparisons"]["skill_vs_short"]["conservative_95"]
        self.assertAlmostEqual(upper, 2 * 0.9875 ** 0.5 - 1)
        self.assertAlmostEqual(lower, -upper)

    def test_rejects_different_protocol_or_same_skill_even_if_resealed(self):
        original = self.ablation["protocol"]
        for change in (dict(version="other"), dict(jobs=3), dict(input=1), dict(tools=False), dict(skill="a" * 64),
                       dict(skill=None), dict(skill="bad"), dict(seed=None)):
            self.ablation["protocol"] = original | change
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "protocol|skill"):
                self.report()

    def test_rejects_changed_allocation_and_duplicate_blind_id(self):
        self.ablation["open"] = ["x4"]
        with self.assertRaisesRegex(ValueError, "allocation"):
            self.report()
        self.ablation["open"] = ["x5"]
        self.ablation["problems"]["x1a"] = "changed"
        self.ablation["records"][0]["status"] = "unknown"
        with self.assertRaisesRegex(ValueError, "allocation"):
            self.report()
        self.ablation["problems"]["x1a"] = self.main["problems"]["x1a"]
        self.ablation["records"][0]["id"] = self.main["records"][0]["id"]
        self.other.clear()
        with self.assertRaisesRegex(ValueError, "ID"):
            self.report()

    def test_rejects_wrong_arms_and_cross_run_labels(self):
        self.other.update(self.labels)
        with self.assertRaisesRegex(ValueError, "IDs"):
            self.report()
        self.other.clear()
        self.ablation["arms"].append("short")
        with self.assertRaisesRegex(ValueError, "arms"):
            self.report()
