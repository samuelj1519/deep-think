"""Independent expectations for the fixed-material trial runner."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from trials import bench


def events(answer="yes", count=20):
    return "\n".join(json.dumps(event) for event in [
        {"type": "item.completed", "item": {"type": "agent_message",
                                         "phase": "final_answer", "text": answer}},
        {"type": "turn.completed", "usage": {"input_tokens": count,
         "cached_input_tokens": 2, "output_tokens": 12}},
    ])


class TrialRunner(unittest.TestCase):
    def test_missing_and_mismatched_receipts(self):
        self.assertEqual(bench.parse(events())["answer"], "yes")
        for invalid in ("", "{}", events() + "\n" + events(), events(count=1)):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                bench.parse(invalid)

    def test_tools_are_observable(self):
        item = {"type": "item.completed", "item": {"type": "command_execution", "command": "echo hello"}}
        self.assertEqual(bench.parse(json.dumps(item) + "\n" + events())["tools"], ["command_execution"])

    def test_never_mix_two_turns(self):
        first, end = events().splitlines()
        start = '{"type":"turn.started"}'
        self.assertEqual(bench.parse(start + "\n" + events())["answer"], "yes")
        for lines in ([start, end, start, first], [end, first], [start, first, start, end]):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                bench.parse("\n".join(lines))

    def test_protocol_drift_rejected_even_with_new_digest(self):
        data = bench.verify(bench.read(Path(__file__).resolve().parents[1] / "trials/pilot/run.json"))
        for change in ({"input": 500}, {"tools": 1}, {"argv": []}, {"seconds": 9999}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "protocol"):
                bench.verify(bench.seal(dict(data, protocol=data["protocol"] | change)))

    def test_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "labels"
            p.write_text('{"a":true,"a":true}')
            with self.assertRaises(ValueError):
                bench.read(p)

    def test_binding(self):
        original = {"records": [], "problems": {"f1a": "test"}}
        bound = bench.seal(original)
        self.assertEqual(bench.verify(bound), original)
        bound["problems"]["f1a"] = "different"
        with self.assertRaisesRegex(ValueError, "digest"):
            bench.verify(bound)

    def test_result_cannot_claim_success_without_corresponding_receipt(self):
        data = bench.read(Path(__file__).resolve().parents[1] / "trials/pilot/run.json")
        row = data["records"][0]
        row["calls"].clear()
        with self.assertRaisesRegex(ValueError, "receipt"):
            bench.verify(bench.seal({k:v for k,v in data.items() if k != "digest"}))

    def test_opponent_shares_budget_and_does_not_see_draft(self):
        prompts = []

        def respond(prompt, remaining):
            prompts.append((prompt, remaining))
            return bench.parse(events("critique" if len(prompts) == 1 else "final",
                                      bench.INPUT // 2 + 1))

        r = bench.attempt("opponent", "original", respond)
        self.assertEqual(r["status"], "over_budget")
        self.assertEqual(r["answer"], "final")
        self.assertEqual(r["input"], 2 * (bench.INPUT // 2 + 1))
        self.assertNotIn("final", prompts[0][0])
        self.assertIn("critique", prompts[1][0])
        self.assertLessEqual(prompts[1][1], prompts[0][1])

    def test_no_replay_after_failure(self):
        with patch("trials.bench.parse", side_effect=ValueError("missing")) as fail:
            row = bench.attempt("opponent", "x", fail)
        self.assertEqual(row["status"], "error")
        self.assertEqual(fail.call_count, 1)
        self.assertIsNone(row["input"])

    def test_tool_violation_stops_dispatch(self):
        def respond(prompt, remaining):
            return dict(bench.parse(events()), tools=["web_search"])
        row = bench.attempt("opponent", "x", respond)
        self.assertEqual(row["status"], "violation")
        self.assertEqual(len(row["calls"]), 1)
