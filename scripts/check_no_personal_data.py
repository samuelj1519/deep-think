#!/usr/bin/env python3
"""Flag private paths and unauthorized email addresses in repository text."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".venv", "dist", ".pytest_cache", ".vscode"}
PRIVATE_PATH = re.compile(
    r"(?:/(?:Users|home)/[^/\s]+|[A-Za-z]:\\Users\\[^\\\s]+|~[/]Library|Mobile\s+Documents)",
    re.IGNORECASE,
)
EMAIL = re.compile(r"[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}")
AUTHOR = "samuelj1519@gmail.com"


def scan_text(text, label):
    errors = []
    if PRIVATE_PATH.search(text):
        errors.append(f"{label}: possible private path or personal workspace")
    if any(address.lower() != AUTHOR for address in EMAIL.findall(text)):
        errors.append(f"{label}: email address outside the author identity")
    return errors


def scan_path(root):
    if not root.is_dir():
        raise ValueError("expected a directory to scan")
    errors = []
    for folder, dirs, files in root.walk():
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = folder / name
            label = path.relative_to(root).as_posix()
            if path.is_symlink() or not path.is_file():
                errors.append(f"{label}: expected a regular file")
                continue
            try:
                text = path.read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                continue
            errors.extend(scan_text(text, label))
    return sorted(errors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        errors = scan_path(args.path)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if errors:
        parser.error("\n".join(errors))
    print("personal data checks passed")


if __name__ == "__main__":
    main()
