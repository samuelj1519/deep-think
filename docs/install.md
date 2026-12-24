# Install Deep Think

Choose one method. The installed skill is a single file at `deep-think/SKILL.md`. Check for an existing copy in your project and user settings first.

## Install with npx

With Node.js and npm installed, open your project and run the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.2.0/SKILL.md
```

Review the scope and targets before confirming. Append `--global` for a user-wide installation or `--agent` followed by a target below to select an agent. A project install can create or update `skills-lock.json`.

| Agent | Optional flag | Project folder |
|---|---|---|
| Antigravity CLI | `--agent antigravity-cli` | `.agents/skills/deep-think/` |
| Claude Code | `--agent claude-code` | `.claude/skills/deep-think/` |
| Codex | `--agent codex` | `.agents/skills/deep-think/` |
| Cursor | `--agent cursor` | `.agents/skills/deep-think/` |
| Gemini CLI | `--agent gemini-cli` | `.agents/skills/deep-think/` |

These are project destinations for `skills` 1.12.2. Several agents share a directory, so one copy may be visible to more than one agent. Check [other targets](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) in the CLI documentation. Installation alone does not establish that the host loaded the skill.

### Which GitHub URL should I use?

The versioned `/raw/` URL above downloads just the skill. The shorthand `npx skills add samuelj1519/deep-think` follows the default branch and can copy the entire repository, including tests and research data, because the root is the skill directory. Use the versioned file for a minimal installation.

## Install from the release ZIP

Download [deep-think-0.2.0.zip](https://github.com/samuelj1519/deep-think/releases/download/v0.2.0/deep-think-0.2.0.zip) and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.2.0/SHA256SUMS) into an empty folder. GitHub's automatic source archives include the whole project.

### Verify the download

On macOS or Linux, open the download folder and run the following commands.

```sh
shasum -a 256 -c SHA256SUMS &&
unzip -Z1 deep-think-0.2.0.zip
```

Linux also supports `sha256sum -c SHA256SUMS`. On Windows, compare `Get-FileHash .\deep-think-0.2.0.zip -Algorithm SHA256` with the checksum and inspect the ZIP contents.

Stop if the checksum fails or the listing contains anything other than `deep-think/SKILL.md`. Extract into an empty folder and review the file. Keep the [MIT notice](../LICENSE) when redistributing the skill. The archive comment contains the full notice.

### Choose one location

Copy the extracted `deep-think` folder into your agent's skills directory. For a project install, use the [table above](#install-with-npx) to check the final path. For example, Claude Code should see `.claude/skills/deep-think/SKILL.md`. Avoid nesting another `deep-think` folder inside it.

## Check discovery

Open the project in your agent, select `deep-think` explicitly and try an [example](examples.md). Invocation varies by host. In Codex CLI, type `$deep-think` followed by the question.

If the skill is missing, check the directory depth and installation scope, then reopen the agent. If it appears twice, check for project and user copies. A plausible answer alone cannot tell you which file loaded.

## Export from source

On macOS or Linux with Python 3.12, run these commands from the root of a trusted checkout. They create an empty staging directory for the export.

```sh
stage="$(mktemp -d)" &&
stage="$(cd "$stage" && pwd -P)" &&
python3 scripts/export_deep_think.py "$stage/deep-think" &&
cmp SKILL.md "$stage/deep-think/SKILL.md" &&
printf '%s\n' "$stage/deep-think"
```

The [exporter](../scripts/export_deep_think.py) refuses links, parent traversal and overwrites. After an interruption, use a fresh directory. Copy the verified folder as described [above](#choose-one-location).

## Update or remove

Keep a backup of local edits outside the skill search path. To update a pinned installation, review the new version and repeat your original installation method with its new URL or archive.

For a CLI install, run `npx skills remove deep-think` in the original project. Match the original `--agent` or `--global` options where applicable. Review the targets and any lockfile change. For a manual install, remove only the folder you copied. Removing a shared directory affects every agent that reads it. Check that the entry disappears and other skills are still available.

[Back to the README](../README.md)
