# Deep Think

An [Agent Skill](https://agentskills.io/specification) for questions where one more check could change the answer. Ask it to test a claim, find a way around a constraint, or revisit a decision after a correction.

[Install v0.1.0](https://github.com/samuelj1519/deep-think/releases/tag/v0.1.0) · [Read the skill](SKILL.md) · [Try the examples](docs/examples.md) · [MIT License](LICENSE)

## Try a question

Select `deep-think` in your agent and ask a question in your own words.

> Three people each read at least two of the same three articles. Must there be an article everyone read? Can we still get everyone into a discussion without assigning more reading?

**No single article is guaranteed.** The three readers could have read AB, BC, and AC. But every pair must share at least one article. Let two readers discuss their common article, then rotate in the third reader for a second exchange. If everyone has to discuss the same article, check their reading lists first.

For a longer example, [follow a printing quote through a price correction](docs/examples.md). See which decision changes and which still holds.

## Install with npx

Run this from your project with Node.js and npm installed. Review the installation scope and destinations before confirming.

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.1.0/SKILL.md
```

The versioned URL installs only the skill. To target a specific agent, append an option such as `--agent claude-code` or `--agent cursor`. [See the tested targets](docs/install.md#install-with-npx), including Codex, Gemini CLI, and Antigravity CLI.

Prefer the [GitHub shorthand](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)? It follows the default branch and can copy the full repository, including the tests and trial data.

```sh
npx skills add samuelj1519/deep-think
```

### Install without Node.js

1. Download [deep-think-0.1.0.zip](https://github.com/samuelj1519/deep-think/releases/download/v0.1.0/deep-think-0.1.0.zip) and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.1.0/SHA256SUMS). [Verify the download](docs/install.md#verify-the-download) and extract it into an empty folder.
2. Copy the extracted `deep-think/` folder to [your agent's skills directory](docs/install.md#choose-one-location). Check for an existing copy first.
3. Open the project in your agent, select `deep-think`, and ask your question.

The skill is one Markdown file. It needs no Python environment, account of its own, or personal knowledge base. Your host controls model access, tools, and permissions. Give it the facts and sources you want it to use.

[Install for all projects, export from source, or remove the skill](docs/install.md)

## When to use it

| If you are wondering… | Try asking… |
|---|---|
| Whether reports agree independently | “Trace these three reports back to the original observations. What do they actually establish?” |
| Whether an apparent constraint is binding | “Keep the deadline and budget fixed. Is there a different way to achieve the same goal?” |
| What would reverse a choice | “Which assumption matters most, and where does the recommendation change?” |
| Whether a correction matters | “Update the conclusions that depended on the old figure. What still holds?” |

For a straightforward request such as reformatting a table, the native agent is usually enough.

## Evidence and limits

A small [four-way trial](trials/results.md) compared the native agent, a short prompt, Deep Think, and a separate critic. Deep Think passed four of four objective question pairs. The native agent passed three. The difference came from one more complete explanation, and two open-ended responses were missing across the study. This sample cannot establish a general advantage.

The trial used Chinese prompts and a Chinese skill. You can [reproduce the scores offline](trials/README.md) using the English translations. The English edition has no separate performance study.

## Explore the project

- [Design rationale](docs/design-v4.md) and [evaluation plan](docs/research/acceptance-v4.md)
- [Contributing and running the tests](CONTRIBUTING.md) and [reporting a security concern](SECURITY.md)
- [Changelog](CHANGELOG.md) and [MIT License](LICENSE)

The root [SKILL.md](SKILL.md) is the complete runtime. The scripts, tests, and trial archive are for development and evaluation.
