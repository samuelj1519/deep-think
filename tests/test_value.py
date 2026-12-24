"""The paired denominator includes ties, failed answers and contested judgments."""
import unittest
from copy import deepcopy

from trials.value import replay


class PairedValue(unittest.TestCase):
    def test_direction_requires_both_judges_and_an_adequate_winner(self):
        self.assertEqual(replay.compare((3, 3), (2, 2)), "win")
        self.assertEqual(replay.compare((2, 1), (3, 2)), "loss")
        self.assertEqual(replay.compare((2, 3), (2, 2)), "contested")
        self.assertEqual(replay.compare((3, 2), (2, 3)), "contested")
        self.assertEqual(replay.compare((2, 2), (2, 2)), "tie")
        self.assertEqual(replay.compare((1, 1), (0, 0)), "neither")
        self.assertEqual(replay.votes({"answer": "x " * 141, "j": [3, "ok"], "k": [2, "ok"]}), (1, 1))

    def test_replay_checks_all_records(self):
        original = replay.load()
        self.assertEqual(replay.report(original), replay.read(replay.ROOT / "score.json"))
        for mutation in ("absent", "duplicate", "wrong arm", "meter", "vote", "prompt"):
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                data = deepcopy(original)
                rows = data["rows"]
                arms = rows[0]["answers"]
                first = arms["A"]
                if mutation == "absent":
                    rows.pop()
                elif mutation == "duplicate":
                    rows[-1] = rows[0]
                elif mutation == "wrong arm":
                    arms["C"], arms["D"] = arms["D"], arms["C"]
                elif mutation == "meter":
                    first["input"] = 42001
                elif mutation == "vote":
                    first["j"][0] = 9
                else:
                    data["tasks"][rows[0]["id"]]["ask"] += " Changed"
                replay.validate(data)
