# Deep Think

A single-file [Agent Skill](https://agentskills.io/specification) for exploring a field, thinking through a disagreement, reading a work closely or revisiting a decision when the evidence changes.

[Read the skill](SKILL.md) · [Examples](docs/examples.md) · [Release v0.2.0](https://github.com/samuelj1519/deep-think/releases/tag/v0.2.0) · [MIT](LICENSE)

## Install

Run this in your project with Node.js and npm. Choose your agent and installation scope when prompted.

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.2.0/SKILL.md
```

Prefer a manual install? Download the [ZIP](https://github.com/samuelj1519/deep-think/releases/download/v0.2.0/deep-think-0.2.0.zip) and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.2.0/SHA256SUMS), then [verify and copy the skill](docs/install.md#verify-the-download).

[Installation and removal](docs/install.md) covers Antigravity CLI, Claude Code, Codex, Cursor and Gemini CLI. The skill needs no separate account, scripts or knowledge base. Your agent supplies the model, tools and permissions.

## Try it

Select `deep-think` explicitly in your agent. Ask in your own words. Include any sources, constraints or competing views that matter.

> We started rotating partners at our Saturday dance. By the third tune, 21 of 24 newcomers had danced, up from 12 of 22. One wrote, “I danced all three. Easier than being the only one to step out.” Should we make rotation the rule?

An edited answer to this fictional question starts with a tension in the numbers. **The same arrangement can make it easier to join and harder to leave.** Break up the whole line between tunes so anyone can step away before the next pairing. Then ask two questions. Was there a dance you wanted but couldn't get? Was there one you wanted to pass on but felt you couldn't?

[Read the full discussion](docs/works/discussion.md) to see what else changed on those nights and how an objection reshapes the caller's announcement.

## Explore other questions

| Start with | Then ask |
|---|---|
| [An unfamiliar field](docs/works/research.md) | Two studies report different success rates. Did they count the same event? |
| [A short story](docs/works/reading.md) | Why does the father leave a hinge squeaking? What would a silent door change? |
| [A price comparison](docs/examples.md#revisit-the-answer) | The supplier corrected one fee. Which orders should we move? |

[How the skill works](docs/method.md) explains the reasoning behind these examples.

## What the tests tell us

In [12 paired conversations](trials/distinction/README.md), Deep Think passed every check on all 12 tasks. The native agent did so on nine. The two judges agreed on one clear win. Both answers chose the same delivery van, but only Deep Think calculated both supplier deadlines correctly. The other two differences depended on disputed judgments.

In a [30-question comparison](trials/value/README.md), this version had one win, two losses and 27 ties against v0.1.0. These small synthetic studies do not establish a general advantage. The [original Chinese trial](trials/results.md) used different instructions.

[Reproduce the scores](trials/README.md) · [Contribute](CONTRIBUTING.md) · [Report a security issue](SECURITY.md) · [Changelog](CHANGELOG.md)
