# Deep Think

A single-file [Agent Skill](https://agentskills.io/specification) for explicit use when you want a deep, evidence-backed analysis of a topic, problem, or decision—calibrated to your cognitive level and delivered as a professional report with concrete value for your goal.

[Read the skill](SKILL.md) · [Examples](docs/examples.md) · [Release v0.4.1](https://github.com/samuelj1519/deep-think/releases/tag/v0.4.1) · [MIT](LICENSE)

## Install

Run this in your project with Node.js and npm. Choose your agent and installation scope when prompted.

```sh
npx skills add https://github.com/samuelj1519/deep-think/raw/v0.4.1/SKILL.md
```

Prefer a manual install? Download the [ZIP](https://github.com/samuelj1519/deep-think/releases/download/v0.4.1/deep-think-0.4.1.zip) and [SHA256SUMS](https://github.com/samuelj1519/deep-think/releases/download/v0.4.1/SHA256SUMS), then [verify and copy the skill](docs/install.md#verify-the-download).

[Installation and removal](docs/install.md) covers Antigravity CLI, Claude Code, Codex, Cursor and Gemini CLI. The skill needs no separate account, scripts or knowledge base. Your agent supplies the model, tools and permissions.

## How it works

Select `deep-think` explicitly when a question warrants deeper work than a quick reply. Narrow factual questions and targeted follow-ups still get direct answers.

1. **Calibrate level and scope.** Infers your familiarity and goal from the prompt and conversation, defaulting to clear, jargon-light prose (college-sophomore baseline) unless you signal specialist or beginner depth. Only when a broad topic lacks enough context asks **at most one brief round of 2–3 questions**.
2. **Verify before concluding.** Splits the topic into the 2–4 questions that matter most. With permitted tools, checks primary sources, separates facts from source stance/incentives/opinions, notes what metrics simplify away and time-sensitive dates, looks for disconfirming evidence, and recalculates key figures and boundaries. Without tools, flags prior-knowledge limits and the top facts to verify first.
3. **Deliver a clear report and practical value.** Uses concise declarative headings, natural prose, and compact tables or diagrams where they clarify trade-offs—focusing depth on the 1–2 main tensions rather than padding thin sections: core verdict (lasting mechanisms vs. fast-changing figures) → underlying mechanism, knock-on effects, and third options → decisive evidence and trade-offs → counterarguments, failure modes, and gaps → a cross-disciplinary mental model → practical next steps with a quick self-check for decisions and optional follow-up directions.

## Try it

> Analyze whether we should replace our polling job with event-driven queues. I run a small backend team (3 engineers), process ~50k events/day, and mostly care about reliability and low maintenance rather than sub-second latency.

With enough context provided, Deep Think skips calibration questions, tests the core trade-offs (throughput, failure isolation, operational overhead, exact scaling thresholds), argues the strongest case against switching, and ends with what this means for a 3-engineer team and when to revisit the decision.

See [more examples](docs/examples.md) for adaptive calibration, metric verification, and multi-turn follow-up recalculation.

## Scope and limits

Deep Think is a pure-text protocol, not an external database or model replacement. Actual verification depth depends on the host's model, reasoning effort, tools, and permissions. Historical synthetic comparisons from v0.1.0–v0.2.0 remain archived in the [`v0.2.0` Git tag](https://github.com/samuelj1519/deep-think/tree/v0.2.0); this protocol has not yet been re-benchmarked in controlled trials.

[Contribute](CONTRIBUTING.md) · [Report a security issue](SECURITY.md) · [Changelog](CHANGELOG.md)
