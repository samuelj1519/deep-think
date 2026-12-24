"""Exercise the checks in an isolated Git repository."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.check_guardrails import SKILL, check_repo
from scripts.check_no_personal_data import scan_path

ROOT = Path(__file__).resolve().parents[1]


class Guardrails(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.skill = self.repo / SKILL
        self.original = (ROOT / SKILL).read_text()
        self.skill.write_text(self.original)
        self.log = self.repo / "CHANGELOG.md"
        self.log.write_text("Initial release\n")
        self.plan = self.repo / "trials/plan-b.md"
        self.result = self.repo / "trials/evidence/four.json"
        self.result.parent.mkdir(parents=True)
        self.plan.write_text("Require two passes.\n")
        self.result.write_text("{}\n")
        self.commit_baseline()

    def commit_baseline(self):
        for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "Test baseline"]):
            subprocess.run(
                ["git", "-c", "user.name=Samuel-J", "-c", "user.email=samuelj1519@gmail.com",
                 "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null", *args],
                cwd=self.repo, check=True,
            )

    def test_relocated_skill_retains_the_reviewed_boundaries(self):
        nested = self.repo / "input" / SKILL
        nested.parent.mkdir()
        self.skill.rename(nested)
        self.commit_baseline()
        nested.rename(self.skill)
        self.assertEqual(check_repo(self.repo, "HEAD"), [])
        self.skill.write_text(self.original.replace("Never invent evidence.", "Guess."))
        self.assertTrue(check_repo(self.repo, "HEAD"))

    def test_reject_ambiguous_baseline(self):
        nested = self.repo / "input" / SKILL
        nested.parent.mkdir()
        nested.write_text(self.original)
        self.commit_baseline()
        with self.assertRaisesRegex(ValueError, "exactly one"):
            check_repo(self.repo, "HEAD")

    def test_additional_checks_and_log_entries_are_allowed(self):
        self.skill.write_text(self.original.replace("## Boundaries", "Check units twice.\n\n## Boundaries"))
        self.log.write_text("Initial release\nMore checks\n")
        self.assertEqual(check_repo(self.repo, "HEAD"), [])

    def test_approval_and_numbers_cannot_mask_weaker_wording(self):
        self.log.write_text("Initial release\nOwner approved.\n")
        self.skill.write_text(self.original.replace("Never invent evidence.", "After 10 attempts guess."))
        self.assertTrue(check_repo(self.repo, "HEAD"))
        self.skill.write_text(self.original.split("## Boundaries")[0])
        with self.assertRaises(ValueError):
            check_repo(self.repo, "HEAD")

    def test_preserve_plans_evidence_and_changelog(self):
        self.plan.write_text("Require one pass.\n")
        self.result.unlink()
        self.log.write_text("Rewritten release\n")
        self.assertEqual(len(check_repo(self.repo, "HEAD")), 3)

    def test_preserve_english_study_inputs_and_scores(self):
        records = [self.repo / "trials" / study / name
                   for study in ("value", "distinction") for name in ("study.json", "score.json")]
        records.append(self.repo / "trials/value/PLAN.md")
        for file in records:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text("Original")
        self.commit_baseline()
        for file in records:
            file.write_text("Changed")
        errors = check_repo(self.repo, "HEAD")
        for file in records:
            self.assertIn(f"preserve recorded trial material: {file.relative_to(self.repo)}", errors)

    def test_missing_baseline_does_not_pass(self):
        with self.assertRaisesRegex(ValueError, "baseline unavailable"):
            check_repo(self.repo, "nonexistent")


class Privacy(unittest.TestCase):
    def test_detect_private_paths_contacts_and_csv_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "log").write_text("samuelj1519@gmail.com\n")
            self.assertEqual(scan_path(root), [])
            (root / "log").write_text("/Us" + "ers/example/data\n" + "private@" + "example.org")
            (root / "records.csv").write_text("key,value\nx,1\n")
            self.assertEqual(len(scan_path(root)), 3)
