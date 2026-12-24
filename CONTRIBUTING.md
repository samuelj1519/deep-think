# Contributing to Deep Think

Start with a concrete question where the answer missed something that mattered. In a [public issue](https://github.com/samuelj1519/deep-think/issues), share a synthetic example, what went wrong and how someone can check a better answer. Report sensitive problems [privately](SECURITY.md). Never include private conversations, account details, local paths or credentials.

## What belongs here

- The root [SKILL.md](SKILL.md) is the entire runtime. Keep selection explicit, guidance domain-independent and the final `## Boundaries` section intact. Explain which judgment your change improves and include a nearby case where a direct answer suffices.
- [Examples](docs/examples.md) illustrate how to use the skill with synthetic cases. Keep the [README](README.md) concise and honest about limitations.
- Historical synthetic evaluations from v0.1.0–v0.2.0 are archived in Git tag `v0.2.0`. Do not re-add bulky trial records or personal data to the main branch.

## Check a change

Use Git and Python 3.12+ on macOS or Linux. Run these commands from the repository root. All checks use the standard library and need no model account.

```sh
python3 scripts/build.py --check
python3 scripts/check_no_personal_data.py
python3 scripts/check_guardrails.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py
```

The guard compares against `origin/main`. In a fork, fetch the upstream branch and use `--base upstream/main` if that is your reviewed baseline. When fixing a bug, include a failing case and a valid neighboring case.

In your pull request, describe the user impact, checks run and limitations. Use your own Git identity and contribute only material you can share under the [MIT License](LICENSE).

## Release checklist for maintainers

1. Update `VERSION`, [README.md](README.md) and [docs/install.md](docs/install.md) links, and append the release entry to [CHANGELOG.md](CHANGELOG.md).
2. Run the checks above on a clean copy. Confirm the ZIP contains only the regular file `deep-think/SKILL.md` (byte-identical to the root file), carries `LICENSE` in the archive comment and matches `dist/SHA256SUMS`.
3. Tag the reviewed commit on `main` with an annotated version tag, verify CI, and publish the GitHub release with the versioned ZIP and `SHA256SUMS`.
4. Download both release assets and verify their checksums and contents before closing the release.
