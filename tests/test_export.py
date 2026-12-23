"""B1. Export the root SKILL.md from outside the repository."""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SkillExport(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "repo"
        self.script = self.repo / "scripts/export_deep_think.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(ROOT / "scripts" / self.script.name, self.script)
        self.source = self.repo / "SKILL.md"
        shutil.copyfile(ROOT / "SKILL.md", self.source)
        self.target = self.root / "new skills/deep-think"
        self.target.parent.mkdir()
        self.work = self.root / "empty"
        self.work.mkdir()

    def export(self, target=None):
        return subprocess.run(
            [sys.executable, "-I", "-S", self.script, target or self.target],
            cwd=self.work, env={"HOME": str(self.work)}, capture_output=True, timeout=5,
        )

    def assert_rejected(self, target=None):
        result = self.export(target)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertTrue(result.stderr)
        self.assertNotIn(b"Traceback", result.stderr)

    def assert_exported(self, result, expected):
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, hashlib.sha256(expected).hexdigest().encode() + b"\n")
        self.assertEqual(list(self.target.parent.iterdir()), [self.target])
        self.assertFalse(self.target.is_symlink())
        skill = self.target / "SKILL.md"
        self.assertEqual(list(self.target.iterdir()), [skill])
        self.assertFalse(skill.is_symlink())
        self.assertFalse(skill.samefile(self.source))
        self.assertEqual(skill.read_bytes(), expected)

    def test_clean_export_and_no_overwrite(self):
        expected = self.source.read_bytes()
        self.assert_exported(self.export(), expected)
        self.source.write_bytes(expected + b"\nNew revision.\n")
        self.assert_rejected()
        self.assertEqual((self.target / "SKILL.md").read_bytes(), expected)
        self.assertEqual(list(self.work.iterdir()), [])

    def test_concurrent_exports_have_one_winner(self):
        expected = self.source.read_bytes() + b"\nAnother body.\n"
        self.source.write_bytes(expected)
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(self.export, [self.target] * 4))
        winners = [r for r in results if r.returncode == 0]
        self.assertEqual(len(winners), 1)
        self.assert_exported(winners[0], expected)
        self.assertTrue(all(not r.stdout for r in results if r.returncode))

    def test_only_root_skill_is_a_source(self):
        (self.repo / "README.md").write_text("Repository documentation.")
        nested = self.repo / "examples/deep-think/SKILL.md"
        nested.parent.mkdir(parents=True)
        self.source.rename(nested)
        self.assert_rejected()
        self.assertFalse(self.target.exists())
        expected = nested.read_bytes() + b"\nRoot revision.\n"
        self.source.write_bytes(expected)
        self.assert_exported(self.export(), expected)

    def test_nonempty_destination_parent_is_preserved(self):
        with tempfile.TemporaryDirectory(dir=self.target.parent) as sibling:
            existing = Path(sibling) / "SKILL.md"
            shutil.copyfile(self.source, existing)
            self.assert_rejected()
            self.assertFalse(self.target.exists())
            self.assertEqual(existing.read_bytes(), self.source.read_bytes())
        self.assert_exported(self.export(), self.source.read_bytes())

    def test_no_source_links_or_special_files(self):
        for path in (self.source, self.repo, self.script, self.script.parent):
            original = path.rename(self.root / "original")
            path.symlink_to(original)
            self.assert_rejected()
            self.assertFalse(self.target.exists())
            path.unlink()
            original.rename(path)
        original = self.source.rename(self.root / "original")
        self.source.hardlink_to(original)
        self.assert_rejected()
        self.source.unlink()
        os.mkfifo(self.source)
        self.assert_rejected()
        self.assertFalse(self.target.exists())

    def test_no_target_links_or_path_escape(self):
        alias = self.root / "alias"
        alias.symlink_to(self.target.parent)
        for path in (alias / "deep-think", self.root / "missing/deep-think",
                     self.target.with_name("other"), self.work / ".." / self.target.parent.name / "deep-think"):
            with self.subTest(path=path):
                self.assert_rejected(path)
                self.assertFalse(path.exists())
        self.target.symlink_to(self.work)
        self.assert_rejected()
        self.assertTrue(self.target.is_symlink())
        self.assertEqual(list(self.work.iterdir()), [])

    def test_reject_invalid_skill_before_writing(self):
        for data in (b"---\nname: old\ndescription: OK\n---\nbody",
                     b"---\nname: deep-think\ndescription:  \n---\nbody",
                     b"---\nname: deep-think\ndescription: OK\n---\n",
                     b"\xff"):
            with self.subTest(data=data):
                self.source.write_bytes(data)
                self.assert_rejected()
                self.assertFalse(self.target.exists())
