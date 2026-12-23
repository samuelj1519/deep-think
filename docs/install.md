# Install Deep Think

Choose one installation method. The host needs only `deep-think/SKILL.md`. Review the [skill](../SKILL.md) and check for an existing copy before installing.

## Install with npx

With Node.js and npm installed, open the target project and run the [skills CLI](https://github.com/vercel-labs/skills) against the versioned file.

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.1.0/SKILL.md
```

Review the proposed scope and targets before confirming. The CLI can write a project-level `skills-lock.json`. Add `--global` for a user-wide installation. To choose a specific target, append the corresponding option below.

| Agent | Optional flag | Project directory used by the CLI |
|---|---|---|
| Antigravity CLI | `--agent antigravity-cli` | `.agents/skills/deep-think/` |
| Claude Code | `--agent claude-code` | `.claude/skills/deep-think/` |
| Codex | `--agent codex` | `.agents/skills/deep-think/` |
| Cursor | `--agent cursor` | `.agents/skills/deep-think/` |
| Gemini CLI | `--agent gemini-cli` | `.agents/skills/deep-think/` |

We checked the interactive command and each of these five targets separately in empty projects with `skills` 1.12.2. Each skill directory contained just `SKILL.md`, identical to the published file. These checks cover installation. Each host controls discovery and execution. See the [CLI's supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for other targets.

### Which GitHub URL should I use?

The [CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) accepts repository names, file downloads, and archives. For this project we verified these differences with version 1.12.2.

| Source passed to `npx skills add` | Installed content |
|---|---|
| `https://github.com/samuelj1519/deep-think/raw/v0.1.0/SKILL.md` | Only the v0.1.0 skill |
| `https://github.com/samuelj1519/deep-think/raw/main/SKILL.md` | Only the skill from the default branch |
| `samuelj1519/deep-think` or `https://github.com/samuelj1519/deep-think` | The repository, including tests and trial data |

The CLI copies the skill directory when installing from a repository. In Deep Think, that directory is the repository root. The `--skill deep-think` option selects a skill by name and does not filter its files. Use the download path with `/raw/` for one file. A GitHub page with `/blob/` also installed the whole repository in our test. [Check discovery](#check-discovery) after installation.

## Install from the release ZIP

Use the [release ZIP](https://github.com/samuelj1519/deep-think/releases/download/v0.1.0/deep-think-0.1.0.zip) for a manual installation. GitHub's source archives also contain the evaluation data and development tools.

### Verify the download

Save the ZIP and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.1.0/SHA256SUMS) from the same release into a fresh directory. On macOS or Linux, run the following there.

```sh
shasum -a 256 -c SHA256SUMS &&
unzip -Z1 deep-think-0.1.0.zip
```

On Linux you can also use `sha256sum -c SHA256SUMS`. Stop if verification fails or if the listing contains anything other than `deep-think/SKILL.md`. On Windows, compare `Get-FileHash .\deep-think-0.1.0.zip -Algorithm SHA256` with the checksum in the file.

Extract into an empty folder. Read the skill before enabling it. If redistributing it, retain the [MIT notice](../LICENSE). The ZIP also stores the full notice in its archive comment, visible with `unzip -z deep-think-0.1.0.zip`.

### Choose one location

Use the project path in the [table above](#install-with-npx) or your host's documented user-wide skills location. Preserve the folder name and keep a single copy. For example, a project installation for Claude Code should contain `.claude/skills/deep-think/SKILL.md`. Avoid an extra nested `deep-think/` directory.

## Check discovery

Open the target project and look for `deep-think` in your agent's skill picker. Select it explicitly and try a question from the [examples](examples.md). Invocation syntax varies by host. For example, in the [Codex CLI](https://developers.openai.com/codex/skills/) you can type `$deep-think`. The historical [loading checks](../trials/loading.md) cover Codex only.

If the entry is missing, check the spelling and directory depth, then restart Codex. If you see multiple entries, check both project and user locations. A correct answer alone cannot identify which copy loaded.

## Export from source

From the repository root on macOS or Linux with Python 3.12, create a temporary export for inspection.

```sh
stage="$(mktemp -d)" &&
stage="$(cd "$stage" && pwd -P)" &&
python3 scripts/export_deep_think.py "$stage/deep-think" &&
cmp SKILL.md "$stage/deep-think/SKILL.md" &&
printf '%s\n' "$stage/deep-think"
```

The [exporter](../scripts/export_deep_think.py) reads only the root [SKILL.md](../SKILL.md). It needs a trusted, empty parent directory and refuses links, parent traversal, and overwrites. Use a fresh staging directory after any interrupted export. Copy the verified folder into the location you chose above.

## Update or remove

To update, verify the new download and compare the files. Keep any local edits outside the skill search path before replacing your copy. To uninstall, remove only the `deep-think` folder you installed and confirm it disappears from the selector. Other skills and host settings can stay in place.

[Back to the README](../README.md)
