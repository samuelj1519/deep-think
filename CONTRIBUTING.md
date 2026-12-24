# Contributing to Deep Think

Start with a question where the answer missed something that mattered. In a [public issue](https://github.com/samuelj1519/deep-think/issues), give an invented example, what went wrong and how someone could check a better answer. Report sensitive problems [privately](SECURITY.md). Never include private conversations, account details, local paths or credentials.

## What belongs here

- The root [SKILL.md](SKILL.md) is the entire runtime. Keep selection explicit, the guidance domain independent and the final boundaries intact. Explain which judgment your change improves and give a nearby example where a direct answer is enough.
- [Examples](docs/examples.md) show how to use the skill. Label edited examples and distinguish them from recorded outcomes. Keep the [README](README.md) focused on trying the skill, installing it and understanding the limits of the evidence.
- [Trials](trials/README.md) preserve the original language, questions, judgments, measurements and scores of published experiments. Use new synthetic cases for new claims. Keep exploratory runs and their tooling out of the distribution. Live experiments require separate permission and a budget.

## Check a change

Use Git and Python 3.12 on macOS or Linux. Run these commands from the repository root. The tests and [score replays](trials/README.md) use the standard library and need no model account.

```sh
python3 scripts/build.py --check
python3 scripts/check_no_personal_data.py
python3 scripts/check_guardrails.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py
```

The guard compares against `origin/main`. In a fork, fetch the upstream branch and use `--base upstream/main` if that is your reviewed baseline. Inspect the diff for unintended data. When fixing a bug, include a failing example and a valid neighboring case.

In your pull request, describe the user impact, checks run and limitations. Use your own Git identity and contribute only material you can share under the [MIT License](LICENSE).

## Release checklist for maintainers

1. Confirm the skill matches the version under review. For 0.2.0, keep the tested English text and three worked examples, preserve the original Chinese study in translation and include the two English comparisons with offline replays. Archive unpublished development experiments separately before removing their working copies. Keep historical evidence and safeguards intact.
2. Update `VERSION`, the [installation guide](docs/install.md), README links and release notes. Append to [CHANGELOG.md](CHANGELOG.md). Check both the multi-agent installation command and the manual download path.
3. Obtain independent review and verify the exact source in a clean copy. Run the checks above. Verify that the export and ZIP contain only the regular file `deep-think/SKILL.md`, byte-identical to the root file. Check the ZIP comment against `LICENSE` and the archive against `dist/SHA256SUMS`.
4. Publish the reviewed commit on `main` with its annotated version tag. Confirm both refs and CI before publishing a GitHub release with the versioned ZIP and checksum file. Download both assets and verify them again. Stop on mismatches and check the remote state before retrying any interrupted publication.
