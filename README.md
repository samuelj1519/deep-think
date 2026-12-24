# Deep Think

A single-file [Agent Skill](https://agentskills.io/specification) for explicit use when a question benefits from tighter verification: checking assumptions and metrics, recalculating after inputs change, testing counterexamples, and weighing competing explanations or decisions.

[Read the skill](SKILL.md) · [Examples](docs/examples.md) · [Release v0.3.0](https://github.com/samuelj1519/deep-think/releases/tag/v0.3.0) · [MIT](LICENSE)

## Install

Run this in your project with Node.js and npm. Choose your agent and installation scope when prompted.

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.3.0/SKILL.md
```

Prefer a manual install? Download the [ZIP](https://github.com/samuelj1519/deep-think/releases/download/v0.3.0/deep-think-0.3.0.zip) and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.3.0/SHA256SUMS), then [verify and copy the skill](docs/install.md#verify-the-download).

[Installation and removal](docs/install.md) covers Antigravity CLI, Claude Code, Codex, Cursor and Gemini CLI. The skill needs no separate account, scripts or knowledge base. Your agent supplies the model, tools and permissions.

## Try it

Select `deep-think` explicitly in your agent, then ask in your own words with any constraints, sources or updates that matter.

> A supplier quoted $50 setup plus $1 per poster against our usual $2 per poster. We'll order either 40 or 80 posters.
>
> *Follow-up:* The supplier corrected setup to $90. Everything else stands. What changes?

The update flips the 80-poster choice from the new supplier ($130 vs. $160) to the usual one ($160 vs. $170), shifts break-even from 50 to 90 posters, and drops the quoted 100-poster saving from 25% to 5%, while leaving the 40-poster choice unchanged.

See [more examples](docs/examples.md) for metric verification, counterexamples and constraint-preserving alternatives.

## Scope and evidence

Deep Think is a lightweight optional prompt, not a replacement for the native agent. Small synthetic comparisons archived in the [`v0.2.0` Git tag](https://github.com/samuelj1519/deep-think/tree/v0.2.0) did not establish a general advantage over strong native models; the clearest observed differences appeared on multi-turn updates and exact boundary recalculations.

[Contribute](CONTRIBUTING.md) · [Report a security issue](SECURITY.md) · [Changelog](CHANGELOG.md)
