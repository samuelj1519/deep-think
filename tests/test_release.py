"""Check the distributable in a copy containing only the build inputs."""
import hashlib
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class Release(unittest.TestCase):
    def test_release_links_use_the_packaged_version(self):
        version = (ROOT / "VERSION").read_text().strip()
        base = "https://github.com/samuelj1519/deep-think"
        for file in ("README.md", "docs/install.md"):
            guide = (ROOT / file).read_text()
            self.assertIn(f"npx skills add {base}/raw/v{version}/SKILL.md", guide)
            for name in (f"deep-think-{version}.zip", "SHA256SUMS"):
                self.assertIn(f"{base}/releases/download/v{version}/{name}", guide)
        self.assertIn(f"## [{version}] - ", (ROOT / "CHANGELOG.md").read_text())

    def test_archive_reproduces_the_root_skill_and_notice(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve() / "deep-think"
            (repo / "scripts").mkdir(parents=True)
            for name in ("LICENSE", "VERSION", "SKILL.md", "scripts/build.py", "scripts/export_deep_think.py"):
                shutil.copyfile(ROOT / name, repo / name)
            build = [sys.executable, "-S", repo / "scripts/build.py"]
            expected = subprocess.check_output([*build, "--check"], cwd=tmp)
            output = repo / "dist"
            self.assertFalse(output.exists())
            self.assertEqual(subprocess.check_output(build, cwd=tmp), expected)
            version = (repo / "VERSION").read_text().strip()
            path = output / f"deep-think-{version}.zip"
            payload = path.read_bytes()
            checksum = f"{hashlib.sha256(payload).hexdigest()}  {path.name}\n".encode()
            self.assertEqual(expected, checksum)
            self.assertEqual((output / "SHA256SUMS").read_bytes(), checksum)
            with ZipFile(path) as archive:
                self.assertEqual(archive.comment, (ROOT / "LICENSE").read_bytes())
                self.assertEqual(archive.namelist(), ["deep-think/SKILL.md"])
                info, = archive.infolist()
                self.assertTrue(stat.S_ISREG(info.external_attr >> 16))
                self.assertEqual(archive.read(info), (ROOT / "SKILL.md").read_bytes())

            (repo / "README.md").write_text("This must stay out of the archive.")
            self.assertEqual(subprocess.check_output(build, cwd=tmp), checksum)
            self.assertEqual(path.read_bytes(), payload)
