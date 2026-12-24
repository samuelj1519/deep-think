# Changelog

## [0.1.0] - 2026-12-23

- Introduced a standalone English skill for checking claims, developing alternatives, and revisiting conclusions when evidence changes.
- Added a single-file export, reproducible ZIP, and offline checks.
- Published English translations of the original Chinese trial materials with per-case judgments, resource measurements, and known limitations.
- Placed `SKILL.md` at the repository root and added installation instructions, worked examples, and contribution guidelines.
- Released the project under the MIT License. The ZIP carries the notice in its archive comment.

## [0.2.0] - 2026-12-24

- Expanded the skill's guidance for researching a field, considering objections, reading a work closely and revising an answer when the goal changes.
- Added three worked examples and a guide to the reasoning behind them.
- Simplified installation across agents and kept the runtime to a single Markdown file.
- Added two English comparisons with offline score replays. Preserved the original Chinese study in translation and retired its live collection commands.

## [0.3.0] - 2026-12-24

- Tightened `SKILL.md` around follow-up dependency rechecks, boundary checks, metric and source verification, counterexamples, and competing explanations while preserving `## Boundaries` verbatim.
- Simplified `scripts/export_deep_think.py` to avoid opening ancestor directories from `/`, fixing sandboxed and macOS `/tmp` exports, and expanded frontmatter validation to accept standard Agent Skills metadata.
- Removed bulky historical synthetic trial archives (`trials/`), outdated revision-4 design docs, retired runner dead code, and local tool config from the main branch; historical v0.1.0–v0.2.0 trial records remain preserved in Git tag `v0.2.0`.
- Streamlined repository guardrails, privacy checks, documentation, tests, and CI.
