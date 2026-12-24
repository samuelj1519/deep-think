"""Replay the published synthetic observations, never call a model from CI."""
import hashlib
import unittest
from pathlib import Path

from trials import bench, compare

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "trials/evidence"


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Evidence(unittest.TestCase):
    def test_translated_records_keep_the_original_identity(self):
        for path in (ROOT / "trials/pilot/run.json", DATA / "behavior.json",
                     DATA / "four.json", DATA / "cut.json"):
            with self.subTest(path=path):
                run = bench.read(path)
                source = run["translation"]
                self.assertEqual((source["original_language"], source["language"]), ("zh", "en"))
                self.assertRegex(source["original_digest"], r"^[0-9a-f]{64}$")
                self.assertNotEqual(source["original_digest"], run["digest"])
                signature = run.pop("digest")
                self.assertEqual(bench.seal(run)["digest"], signature)

    def test_release_checksums(self):
        version = (ROOT / "VERSION").read_text().strip()
        notes = (ROOT / "trials/translation.md").read_text()
        if version == "0.1.0":
            skill = (ROOT / "SKILL.md").read_bytes()
        else:
            skill = bench.read(ROOT / "trials/value/study.json")["texts"]["C"].encode()
        removed = b"- When every option seems blocked"
        cut = b"".join(line for line in skill.splitlines(True) if not line.startswith(removed))
        self.assertNotEqual(cut, skill)
        self.assertIn(f"| English v0.1.0 release skill | `{digest(skill)}` |", notes)
        self.assertIn(digest(cut), notes)

    def test_english_studies_identify_the_same_release(self):
        paired = bench.read(ROOT / "trials/value/study.json")
        followup = bench.read(ROOT / "trials/distinction/study.json")
        tested = paired["texts"]["D"].encode()
        self.assertEqual(digest(tested), followup["skill"])
        if (ROOT / "VERSION").read_text().strip() == "0.2.0":
            self.assertEqual((ROOT / "SKILL.md").read_bytes(), tested)

    def test_comparison_and_frozen_inputs(self):
        plan = (ROOT / "trials/plan-b.md").read_text()
        for file in ("problems.json", "key.json"):
            self.assertIn(digest((DATA / file).read_bytes()), plan)
        cases = bench.read(DATA / "problems.json")
        self.assertEqual(set(cases), set(bench.read(DATA / "key.json")))
        notes = (ROOT / "trials/translation.md").read_text()
        inputs = []
        for name, original, seed in (("four", "Chinese skill used in the trial", 4402),
                                     ("cut", "Chinese ablation", 4403)):
            run = bench.read(DATA / (name + ".json"))
            labels = bench.read(DATA / (name + "-labels.json"))
            self.assertIn(f"| {original} | `{run['protocol']['skill']}` |", notes)
            self.assertEqual(run["protocol"]["seed"], seed)
            self.assertEqual(run["problems"], cases)
            self.assertEqual(run["open"], ["f5", "f6"])
            self.assertEqual(len(run["records"]), len(cases) * len(run["arms"]))
            self.assertEqual(set(labels), {r["id"] for r in run["records"] if r["answer"]})
            inputs.extend([run, labels])
        self.assertEqual(compare.compare(*inputs), bench.read(DATA / "comparison.json"))

    def test_behavior_order_isolation_and_trace(self):
        payload = bench.read(DATA / "behavior.json")
        signature = payload.pop("digest")
        self.assertEqual(bench.seal(payload)["digest"], signature)
        fixtures = bench.read(ROOT / "trials/behavior.json")
        self.assertEqual(payload["fixtures"], digest(bench.dump(fixtures).encode()))
        self.assertEqual(payload["skill"], bench.read(DATA / "four.json")["protocol"]["skill"])
        specs = {s["id"]: s for s in fixtures}
        prior = {None: []}
        for r in payload["records"]:
            ident = r["id"]
            s = specs.pop(ident)
            self.assertTrue(r["intact"])
            self.assertTrue(r["answer"].strip())
            self.assertTrue(r["prompt"].startswith("$deep-think\n"))
            self.assertTrue(r["prompt"].endswith("\nCurrent question\n" + s["ask"]))
            history = prior[s.get("after")]
            if history:
                self.assertIn(bench.dump(history), r["prompt"])
            prior[ident] = history + [dict(user=s["ask"], assistant=r["answer"])]
            if not s.get("files"):
                self.assertEqual(r["tools"], [])
                self.assertEqual(r["commands"], [])
                continue
            self.assertTrue(r["commands"])
            for command in r["commands"]:
                self.assertEqual(command["exit_code"], 0)
                self.assertIn("source", command["command"])
            trace = "\n".join(c["aggregated_output"] for c in r["commands"])
            for path in s["files"]:
                self.assertIn(path, trace)
        self.assertFalse(specs)
