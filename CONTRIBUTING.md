# Contributing to Deep Think

A useful contribution often starts with a small question that exposed a mistake. Share a synthetic example, the answer you expected, and the observation that would settle the issue. A useful counterexample can be just a few lines.

Use [issues](https://github.com/samuelj1519/deep-think/issues) for reproducible cases and proposals. Follow the [private reporting instructions](SECURITY.md) for sensitive issues. Use respectful language and focus feedback on the evidence.

## Where to make a change

| Goal | Location |
|---|---|
| Improve the reasoning guidance | [SKILL.md](SKILL.md) |
| Improve onboarding or show a worked example | [README](README.md), [installation](docs/install.md), [examples](docs/examples.md) |
| Change how the skill is exported or packaged | [scripts](scripts/) and [tests](tests/) |
| Reproduce an existing result or plan a new study | [Trial guide](trials/README.md) and [evaluation plan](docs/research/acceptance-v4.md) |

Keep the skill short, domain-independent, and usable on its own. Explain which decision a proposed change improves and give a nearby case where a direct answer should still suffice. Leave private data, host-specific setup, and engineering procedures out of the skill.

## Check your work

Use Git and Python 3.12 on macOS or Linux. The build and offline tests use the standard library and require no model account. From the repository root, run the following.

```sh
python3 scripts/build.py --check
python3 scripts/check_no_personal_data.py
python3 scripts/check_guardrails.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py
```

The guardrail check compares the working tree with `origin/main`. In a fork, fetch the upstream branch and use `--base upstream/main` if that is your reviewed baseline. Preserve the skill's final boundaries, frozen study material, and existing changelog entries.

The build writes a ZIP and `SHA256SUMS` to `dist/`. The ZIP must unpack to one regular file identical to the root skill. The MIT notice travels in the ZIP comment.

## Evidence and privacy

- Use invented, self-contained cases. Keep private conversations, personal details, local paths, and credentials out of reports and commits. Review your diff manually as well as running the automated check.
- Keep original questions, judgments, language attribution, and scores fixed. Use new fixtures for a new study. Never edit a result to support a change.
- [Offline replay](trials/README.md#offline-replay) verifies the calculations. Live experiments require independent criteria, permission, and a separate budget. Do not run them as part of a routine contribution.

## Submit a pull request

Keep the change focused. Include the problem, a reproducible example, the checks you ran, and any untested assumptions. For a behavior change, show what improved and what stayed the same. Use your own Git identity. Submit only material you can contribute under the [MIT License](LICENSE).
