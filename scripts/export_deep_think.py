#!/usr/bin/env python3
"""Export the root SKILL.md into an empty trusted parent directory.

Usage: python3 scripts/export_deep_think.py PARENT/deep-think
Prints the exported SKILL.md SHA-256 on success.
"""

import argparse
import hashlib
import os
import re
import stat
import sys
from pathlib import Path


NAME = "deep-think"
ENTRY = "SKILL.md"
KEY_RE = re.compile(r"^([A-Za-z0-9][A-Za-z0-9_-]*):(.*)$")
O_NOFOLLOW = getattr(os, "O_NOFOLLOW", 0)
O_NONBLOCK = getattr(os, "O_NONBLOCK", 0)


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def _parse_frontmatter(lines: list[str]) -> dict[str, str]:
    """Parse top-level YAML frontmatter fields without third-party dependencies."""
    fields: dict[str, str] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line[0].isspace():
            raise ValueError(f"unexpected indentation in {ENTRY} frontmatter")
        match = KEY_RE.match(line)
        if not match:
            raise ValueError(f"invalid frontmatter line in {ENTRY}")
        key, rest = match.group(1), match.group(2)
        if key in fields:
            raise ValueError(f"duplicate frontmatter field {key!r} in {ENTRY}")
        raw = rest.strip()
        if raw in ("|", "|-", "|+", ">", ">-", ">+"):
            block: list[str] = []
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i][0].isspace()):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            fields[key] = " ".join(block)
            continue
        parts = [raw] if raw else []
        i += 1
        while i < len(lines) and (not lines[i].strip() or lines[i][0].isspace()):
            if lines[i].strip():
                parts.append(lines[i].strip())
            i += 1
        fields[key] = _strip_quotes(" ".join(parts))
    return fields


def validate(data: bytes) -> None:
    """Require valid Agent Skills frontmatter for deep-think and a nonempty body."""
    try:
        lines = data.decode("utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise ValueError(f"{ENTRY} must be valid UTF-8") from exc
    if not lines or lines[0] != "---":
        raise ValueError(f"invalid header or empty body in {ENTRY}")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"invalid header or empty body in {ENTRY}") from exc
    fields = _parse_frontmatter(lines[1:end])
    body = lines[end + 1 :]
    if (
        fields.get("name") != NAME
        or not fields.get("description", "").strip()
        or not any(line.strip() for line in body)
    ):
        raise ValueError(f"invalid header or empty body in {ENTRY}")


def _read_regular_file(path: Path) -> bytes:
    flags = os.O_RDONLY | O_NOFOLLOW | O_NONBLOCK
    with os.fdopen(os.open(path, flags), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"expected a regular {ENTRY} file")
        return stream.read()


def export(target: Path) -> str:
    if target.name != NAME:
        raise ValueError(f"expected a destination named {NAME}")
    if ".." in target.parts:
        raise ValueError("parent traversal is not supported")

    script = Path(__file__)
    source_root = script.parent.parent
    if script.is_symlink() or script.parent.is_symlink() or source_root.is_symlink():
        raise ValueError("use a local non-symlinked copy of the export script")
    source_skill = source_root / ENTRY
    data = _read_regular_file(source_skill)
    validate(data)

    parent = target.parent
    if parent.is_symlink() or not parent.exists() or not parent.is_dir():
        raise ValueError("destination parent must be an existing regular directory")
    if target.is_symlink() or target.exists():
        raise ValueError("destination already exists")
    if any(parent.iterdir()):
        raise ValueError("destination parent must be empty")

    os.mkdir(target, mode=0o700)
    dest = target / ENTRY
    try:
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | O_NOFOLLOW
        with os.fdopen(os.open(dest, flags, 0o600), "wb") as stream:
            stream.write(data)
        if [p.name for p in parent.iterdir()] != [NAME]:
            raise ValueError(f"expected only {NAME} in the destination parent")
        if [p.name for p in target.iterdir()] != [ENTRY]:
            raise ValueError(f"expected only {ENTRY} in {NAME}")
        installed = _read_regular_file(dest)
        if installed != data:
            raise ValueError("exported bytes differ from input")
    except Exception:
        try:
            if dest.exists() or dest.is_symlink():
                dest.unlink()
        except OSError:
            pass
        try:
            target.rmdir()
        except OSError:
            pass
        raise
    return hashlib.sha256(installed).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, metavar="PARENT/deep-think")
    args = parser.parse_args()
    try:
        print(export(args.target))
    except (ValueError, OSError) as exc:
        sys.exit(f"export failed: {exc}")
