#!/usr/bin/env python3
"""Use an existing, empty, trusted local parent with no symlinks or '..'.
On failure, retry in a new parent. Successful exports print the SKILL.md SHA-256.
"""

import argparse
import hashlib
import os
import stat
import sys
from contextlib import ExitStack, contextmanager
from pathlib import Path


NAME = "deep-think"
ENTRY = "SKILL.md"


@contextmanager
def directory(path: Path, parent=None):
    """Open each directory without following links, including ancestors."""
    with ExitStack() as stack:
        for part in path.parts:
            if part == "..":
                raise ValueError("parent traversal is not supported")
            parent = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
            stack.callback(os.close, parent)
        yield parent


def read_skill(folder: int) -> bytes:
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(ENTRY, flags, dir_fd=folder), "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError(f"expected a regular {ENTRY} with no other hard links")
        return stream.read()


def read_package(parent: int) -> bytes:
    if os.listdir(parent) != [NAME]:
        raise ValueError(f"expected only {NAME} in the skill root")
    with directory(Path(NAME), parent) as folder:
        if os.listdir(folder) != [ENTRY]:
            raise ValueError(f"expected only {ENTRY} in {NAME}")
        return read_skill(folder)


def validate(data: bytes) -> None:
    """Require this project's two-field header and a nonempty body."""
    match data.decode("utf-8").splitlines():
        case ["---", name, description, "---", *body]:
            key, _, value = description.partition(": ")
            if (name == f"name: {NAME}" and key == "description"
                    and value.strip() and any(line.strip() for line in body)):
                return
    raise ValueError(f"invalid header or empty body in {ENTRY}")


def export(target: Path) -> str:
    if target.name != NAME:
        raise ValueError(f"expected a destination named {NAME}")
    script = Path(__file__)
    with directory(script.parents[1]) as source:
        if script.parent.is_symlink() or script.is_symlink():
            raise ValueError("use a local copy of the export script")
        data = read_skill(source)
    validate(data)
    with directory(target.parent.absolute()) as parent:
        if os.listdir(parent):
            raise ValueError("destination parent must be empty")
        os.mkdir(NAME, mode=0o700, dir_fd=parent)
        with directory(Path(NAME), parent) as folder:
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
            with os.fdopen(os.open(ENTRY, flags, 0o600, dir_fd=folder), "wb") as stream:
                stream.write(data)
        installed = read_package(parent)
    if installed != data:
        raise ValueError("exported bytes differ from input")
    return hashlib.sha256(installed).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, metavar="PARENT/deep-think")
    args = parser.parse_args()
    try:
        print(export(args.target))
    except (ValueError, OSError) as exc:
        sys.exit(f"export failed: {exc}")
