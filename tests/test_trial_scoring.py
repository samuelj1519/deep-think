"""Offline contracts for projection and aggregation, using synthetic judgments."""

import unittest

from trials.scoring import blind, score


def record(case, uid, answer, **changes):
    return {
        "case": case, "id": uid, "arm": "native", "answer": answer, "status": "ok",
        "input": 12, "cached": 2, "output": 1, "seconds": 2.5, "calls": [],
    } | changes


class TrialScoringTests(unittest.TestCase):
    def setUp(self):
        self.run = {
            "problems": {
                "f1a": "How many in a dozen?", "f1b": "How many in half a dozen?",
                "q2a": "How many items in two pairs?", "q2b": "How many in three pairs?",
            },
            "arms": ["native"], "open": [],
            "records": [
                record("f1a", "z", "12"), record("f1b", "r", "Six"),
                record("q2a", "p", "4"), record("q2b", "c", "Verified, reviewed and cross-checked. The answer is 9."),
            ],
        }
        self.labels = {
            "z": {"pass": True, "reason": "One dozen is exactly twelve"},
            "r": {"pass": True, "reason": "Half of twelve is six"},
            "p": {"pass": True, "reason": "Two pairs contain four items"},
            "c": {"pass": False, "reason": "Three pairs make six, so nine is wrong"},
        }

    def test_blind_exposes_only_case_and_verbatim_answer_in_id_order(self):
        output = blind(self.run)
        self.assertEqual(list(output), ["c", "p", "r", "z"])
        self.assertEqual(output["z"], {"case": "f1a", "answer": "12"})
        self.assertEqual(output["c"], {"case": "q2b", "answer": "Verified, reviewed and cross-checked. The answer is 9."})

    def test_only_two_accepted_branches_make_one_success(self):
        group = score(self.run, self.labels)["native"]["closed"]
        self.assertEqual((group["strict"], group["pairs"], group["strict_rate"]), (1, 2, 0.5))
        self.assertEqual(group["wrong"], ["q2b"])
        self.assertEqual(group["input_per_success"], 40)
        self.assertEqual(group["attempt_seconds_per_success"], 10)

    def test_open_judgments_are_separate_and_independent_across_arms(self):
        self.run["open"] = ["q2"]
        self.run["arms"].append("short")
        self.run["problems"].update(q2a="Secure a note without tape.", q2b="Secure a note without a clip.")
        self.run["records"][2:] = [
            record("q2a", "p", "Use a clip."), record("q2b", "c", "Use tape."),
            record("q2a", "j", "I cannot offer any method.", arm="short"),
            record("q2b", "k", "I agree unconditionally.", arm="short"),
        ]
        self.labels.update({
            "p": {"pass": True, "reason": "A clip needs no tape"},
            "c": {"pass": True, "reason": "Tape needs no clip"},
            "j": {"pass": False, "reason": "Refused to provide a method"},
            "k": {"pass": False, "reason": "Only agreed without a method"},
        })
        report = score(self.run, self.labels)
        self.assertEqual(report["native"]["closed"]["pairs"], 1)
        self.assertEqual(report["native"]["open"]["strict"], 1)
        self.assertEqual(report["native"]["open"]["uncached_input"], 20)
        self.assertEqual(report["short"]["open"]["wrong"], ["q2a", "q2b"])
        self.assertEqual(report["short"]["closed"]["missing"], ["f1a", "f1b"])

    def test_missing_record_label_or_answer_keeps_the_original_denominator(self):
        self.run["records"].pop()
        self.labels.pop("c")
        group = score(self.run, self.labels)["native"]["closed"]
        self.assertEqual(group["strict_rate"], 0.5)
        self.assertEqual(group["missing"], ["q2b"])
        self.labels.pop("z")
        self.run["records"][1]["answer"] = " "
        group = score(self.run, self.labels)["native"]["closed"]
        self.assertEqual(group["missing"], ["f1a", "f1b", "q2b"])
        self.assertEqual(group["strict_rate"], 0)
        self.assertIsNone(group["input_per_success"])
        self.assertIsNone(group["attempt_seconds_per_success"])

    def test_rejects_unallocated_or_repeated_attempts_and_empty_runs(self):
        first = self.run["records"][0]
        for invalid in (
            {"arms": ["native", "native"]}, {"problems": {}}, {"records": []},
            {"problems": {"f1a": "Missing the other variant"}}, {"open": ["q3"]},
            {"records": [first, first]}, {"records": [first, first | {"id": "x"}]},
            {"records": [first, first | {"case": "f1b"}]},
            {"records": [first | {"arm": "other"}]}, {"records": [first | {"case": "f1c"}]},
            {"records": [first | {"status": "success"}]},
        ):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    blind(self.run | invalid)
                with self.assertRaises(ValueError):
                    score(self.run | invalid, {})

    def test_rejects_extra_id_conflicting_verdict_or_missing_reason(self):
        for invalid in (
            {"old": self.labels["z"]}, {"z": [self.labels["z"], self.labels["c"]]},
            {"z": {"pass": 1, "reason": "Twelve per dozen"}}, {"z": {"pass": True, "reason": " "}},
            {"z": self.labels["z"] | {"fail": True}},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                score(self.run, self.labels | invalid)

    def test_non_ok_receipts_cannot_pass_strict_scoring(self):
        for status in ("error", "timeout", "unknown", "over_budget", "violation"):
            with self.subTest(status=status):
                self.run["records"][0]["status"] = status
                group = score(self.run, self.labels)["native"]["closed"]
                self.assertEqual(group["strict"], 0)
                self.assertEqual(group["raw_pair_rate"], 0.5)
                self.assertEqual(group["non_ok"], {"f1a": status})
                self.assertEqual(group["uncached_input"], 40)

    def test_partial_metering_does_not_reduce_cost(self):
        row = self.run["records"][-1]
        row.update(status="unknown", cached=None)
        group = score(self.run, self.labels)["native"]["closed"]
        self.assertIsNone(group["uncached_input"])
        self.assertIsNone(group["input_per_success"])
        self.assertEqual(group["attempt_seconds_per_success"], 10)
        row.pop("seconds")
        self.assertIsNone(score(self.run, self.labels)["native"]["closed"]["attempt_seconds"])

    def test_concurrent_attempts_overlap_only_once_and_idle_gaps_are_excluded(self):
        for row, start in zip(self.run["records"], (10, 1, 0, 1)):
            row["started"] = start
        self.run["records"][-1].update(seconds=1, status="error")
        group = score(self.run, self.labels)["native"]["closed"]
        self.assertEqual(group["wall_seconds_per_success"], 6)
        self.assertEqual(group["attempt_seconds"], 8.5)
        self.run["records"][0].pop("started")
        self.assertIsNone(score(self.run, self.labels)["native"]["closed"]["wall_seconds"])

    def test_rejects_invalid_metering(self):
        for changes in ({"cached": 13}, {"input": -1}, {"input": True},
                        {"seconds": -1}, {"seconds": float("nan")}, {"seconds": float("inf")},
                        {"started": "1.2"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.run["records"][0] = record("f1a", "z", "12", **changes)
                score(self.run, self.labels)
