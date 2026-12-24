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

Keep safeguards at least as strict as the reviewed baseline. Historical synthetic trial archives from v0.1.0–v0.2.0 remain preserved in Git tag `v0.2.0` and should not be re-added to the main branch. Use synthetic materials only. Keep personal names, email addresses, private paths, and user data out of the repository except for the author identity Samuel-J &lt;samuelj1519@gmail.com&gt;.

## Publish

Only the maintainer publishes releases. For maintainer releases, use one-off Git author settings for Samuel-J &lt;samuelj1519@gmail.com&gt;. Contributors use their own identity. Do not change machine-wide Git configuration. Update `VERSION`, the README links, and append to `CHANGELOG.md`. Validate the built archive and checksum on a clean copy. Verify the remote branch, annotated tag, and downloaded release files after publication.
