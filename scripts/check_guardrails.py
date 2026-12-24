#!/usr/bin/env python3
"""Check the skill boundaries, published trial records, and append-only changelog."""
import argparse
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SKILL = "SKILL.md"
FROZEN = (
    "trials/plan-a.md", "trials/plan-b.md", "trials/translation.md",
    "trials/behavior.json", "trials/pilot", "trials/evidence",
    "trials/value/PLAN.md", "trials/value/study.json", "trials/value/score.json",
    "trials/distinction/study.json", "trials/distinction/score.json",
)


def git(root, *args):
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True
    ).stdout


def boundaries(skill):
    marker = b"\n## Boundaries\n"
    if skill.count(marker) != 1 or not skill.partition(marker)[2].strip():
        raise ValueError("expected one nonempty Boundaries section at the end of the skill")
    return skill.partition(marker)[2]


def check_repo(root, base="origin/main"):
    try:
        commit = git(root, "rev-parse", "--verify", "--end-of-options", base + "^{commit}").decode().strip()
    except subprocess.CalledProcessError:
        raise ValueError(f"baseline unavailable: {base}. Specify a reviewed commit with --base.") from None

    errors = []
    # Compare the same single skill even when the source moves.
    paths = git(root, "ls-tree", "-r", "-z", "--name-only", commit).decode().split("\0")
    sources = [path for path in paths if Path(path).name == SKILL]
    if len(sources) != 1:
        raise ValueError("expected exactly one SKILL.md in the reviewed baseline")
    original = git(root, "show", f"{commit}:{sources[0]}")
    if boundaries((root / SKILL).read_bytes()) != boundaries(original):
        errors.append("preserve the reviewed Boundaries section verbatim")
    history = git(root, "show", f"{commit}:CHANGELOG.md")
    if not (root / "CHANGELOG.md").read_bytes().startswith(history):
        errors.append("CHANGELOG.md is append-only")
    changed = git(root, "diff", "--no-renames", "--name-only", "--diff-filter=MDT",
                  commit, "--", *FROZEN).decode().splitlines()
    errors.extend(f"preserve recorded trial material: {path}" for path in changed)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="origin/main", help="reviewed Git revision (default: origin/main)")
    args = parser.parse_args()
    try:
        errors = check_repo(ROOT, args.base)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    if errors:
        parser.error("\n".join(errors))
    print("guardrails ok")


if __name__ == "__main__":
    main()
