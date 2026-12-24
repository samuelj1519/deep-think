"""Regression probes for the independent conversation checks."""
from copy import deepcopy
import unittest

from trials.distinction import replay


class Distinction(unittest.TestCase):
    def test_time_and_evidence_order_per_turn(self):
        names = {"index.txt", "a.txt"}
        row = dict(answer="yes", input=31, cached=2, output=19, reasoning=2,
                   elapsed=180, reads=[["index.txt"], ["a.txt"]])
        replay.usage(row, names)
        for change in [dict(elapsed=180.1), dict(input=84001), dict(output=6001),
                       dict(reads=[["a.txt"], ["index.txt"]]),
                       dict(reads=[["index.txt", "a.txt"]]), dict(reads=[["index.txt"]]),
                       dict(reads=[["index.txt"], ["b.txt"]])]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                replay.usage(row | change, names)

    def test_split_vote_is_not_a_clear_loss(self):
        self.assertEqual(replay.status([[1, 1, 1], [1, 1, 0]]), "split")
        self.assertEqual(replay.status([[1, 0, 1], [1, 1, 0]]), "split")
        self.assertEqual(replay.status([[1, 1, 0], [1, 1, 0]]), "miss")
        self.assertEqual(replay.status([[1, 1, 1], [1, 1, 1]]), "pass")

    def test_frozen_replay(self):
        data = replay.load()
        self.assertEqual(replay.report(data), replay.read(replay.HERE / "score.json"))
        for failure in ("missing", "swap", "quote", "context", "calibration", "blind", "control"):
            with self.subTest(failure=failure), self.assertRaises(ValueError):
                altered = deepcopy(data)
                key, other = list(data["assignment"])[:2]
                if failure == "missing":
                    del altered["responses"][key]
                elif failure == "swap":
                    altered["assignment"][key] = altered["assignment"][other]
                elif failure == "quote":
                    altered["marks"]["j"][key][1][2] = "fabricated excerpt"
                elif failure == "context":
                    altered["responses"][key][0]["answer"] += " Earlier text changed."
                elif failure == "blind":
                    altered["blind"]["k"].pop()
                elif failure == "control":
                    altered["controls"]["active"]["answer"] = "NONE"
                else:
                    altered["qualification"]["j"].popitem()
                replay.report(altered)
