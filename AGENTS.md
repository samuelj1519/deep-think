# Maintaining Deep Think

The only runtime source is [SKILL.md](SKILL.md) at the repository root. Keep it self-contained. Do not add personal data, domain-specific workflows, trial records, or engineering procedures to the skill. The export script and ZIP must deliver exactly one regular file at `deep-think/SKILL.md`. Keep the MIT notice in the archive comment.

## Check a change

```sh
python3 scripts/build.py --check
python3 scripts/check_no_personal_data.py
python3 scripts/check_guardrails.py
python3 -m unittest discover -s tests -v
python3 scripts/build.py
```

Keep safeguards at least as strict as the reviewed baseline. Preserve recorded results and their original language attribution. Never change an old result to match the current skill. Use new fixtures and separate evidence for a new experiment. Use synthetic materials only. Keep personal names, email addresses, private paths, and user data out of the repository except for the author identity Samuel-J &lt;samuelj1519@gmail.com&gt;.

## Publish

Only the maintainer publishes releases. For maintainer releases, use one-off Git author settings for Samuel-J &lt;samuelj1519@gmail.com&gt;. Contributors use their own identity. Do not change machine-wide Git configuration. Update `VERSION`, the README links, and append to `CHANGELOG.md`. Validate the built archive and checksum on a clean copy. Verify the remote branch, annotated tag, and downloaded release files after publication.
