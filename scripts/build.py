#!/usr/bin/env python3
"""Build a reproducible, single-file Deep Think release using the real exporter."""
import argparse
import hashlib
import io
from pathlib import Path
import re
import tempfile
from zipfile import ZipFile, ZipInfo

from export_deep_think import export

ROOT = Path(__file__).resolve().parents[1]
ENTRY = "deep-think/SKILL.md"


def package():
    notice = ROOT / "LICENSE"
    if notice.is_symlink() or not notice.is_file():
        raise ValueError("expected a regular LICENSE file")
    license_text = notice.read_bytes()
    if not license_text.startswith(b"MIT License\n") or len(license_text) > 65535:
        raise ValueError("expected the MIT notice to fit in the ZIP comment")
    with tempfile.TemporaryDirectory() as tmp:
        parent = Path(tmp).resolve()
        expected = export(parent / "deep-think")
        skill = (parent / ENTRY).read_bytes()
    output = io.BytesIO()
    info = ZipInfo(ENTRY)
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    with ZipFile(output, "w") as archive:
        archive.comment = license_text
        archive.writestr(info, skill)
    with ZipFile(output) as archive:
        if archive.comment != license_text:
            raise ValueError("unexpected archive license")
        if archive.namelist() != [ENTRY] or hashlib.sha256(archive.read(ENTRY)).hexdigest() != expected:
            raise ValueError("unexpected archive contents")
    return output.getvalue()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="validate in memory without writing files")
    args = cli.parse_args()
    version = (ROOT / "VERSION").read_text().strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        cli.error("invalid VERSION")
    name = f"deep-think-{version}.zip"
    data = package()
    checksum = f"{hashlib.sha256(data).hexdigest()}  {name}\n"
    if not args.check:
        target = ROOT / "dist"
        target.mkdir(exist_ok=True)
        if target.is_symlink() or any((target / k).is_symlink() for k in (name, "SHA256SUMS")):
            cli.error("refusing a linked output path")
        with tempfile.TemporaryDirectory(dir=target) as tmp:
            for filename, payload in [(name, data), ("SHA256SUMS", checksum.encode())]:
                item = Path(tmp) / filename
                item.write_bytes(payload)
                item.replace(target / filename)
    print(checksum, end="")


if __name__ == "__main__":
    main()
