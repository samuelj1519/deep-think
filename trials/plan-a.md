# Phase A · Establish the evaluation baseline

This plan governed the original Chinese pilot. It preceded [Phase B](plan-b.md), which tested the skill. See the [evaluation protocol](../docs/research/acceptance-v4.md), [pilot results and replay commands](README.md), and [translation notes](translation.md).

The original revision 4 design set was identified by `8f67a5adfb7885d3e2851b64dc9db3f39961d0a02cd0f6acfa07c724564e41c6`. The [English design](../docs/design-v4.md) describes the same proposal.

## Objective

Establish whether the evaluation can distinguish a correct answer from a convincing error before comparing approaches. A keyword-only response had received 14/14 from an earlier check. Phase A therefore required a reviewer who had no part in answering the questions to judge actual responses against independently prepared criteria.

Keep the answer key away from respondents. Give reviewers anonymous answers, questions, and criteria, then freeze their judgments before revealing arms. Use local Python 3.12 standard-library tools to preserve the pairing, provenance, and missing observations. Use only authorized synthetic data.

## Acceptance checks

| Check | Procedure | Required outcome |
|---|---|---|
| A1 · Blind review | Include different valid methods and phrasings, a refusal, empty agreement, and a wrong answer full of technical terms. | Sound alternatives pass. Empty or incorrect responses fail. |
| A2 · Aggregation | Score one successful pair and one failed pair. Repeat with omissions, duplicate or conflicting records, a wrong version, an empty sample, and invalid receipts. | The first score is 1/2. Omissions stay in the denominator. Reject invalid inputs and never credit a failed receipt. |
| A3 · Live pilot | Randomly interleave at least one new pair across native sessions and sessions with a fixed short prompt. Use fresh directories and the same CLI settings and limits. | Preserve prompts, answers, CLI version, context, usage, tool events, and failures. Verify the procedure independently. A perfect score is unnecessary. |

## Equal opportunity and cost

Use a signed-in ChatGPT subscription with Codex CLI, requested model `gpt-6.3-astra`, and low effort. Exclude API keys, paid API calls, and quota purchases. Use read-only sessions without personal context, web search, or delegation. Give every call fresh temporary directories. Retain host sign-in without copying credentials or changing everyday settings. Treat external material as data.

Apply limits across all calls for each variant within an arm. Allow early completion. Check the remaining budget before each call and enforce the remaining time at dispatch. In the planned opponent arm, a separate session sees the question before any answer. The answering session then evaluates its objection. Both share one budget.

Use `turn.completed` receipts for token counts and caller timing for elapsed time. Token and tool limits checked after a call determine eligibility. Keep overages, timeouts, missing data, and retries visible. Never resend an unresolved call without first establishing its outcome. Freeze the main experiment's parameters before viewing its results.

## Exit criteria

Link each anonymous ID to the case, arm, prompt, response record, and judgment. An independent reviewer must check the fixed candidate on a clean copy and replay the results. Leave unsupported findings open. Correct failures and repeat review after changes.

If the exact server snapshot cannot be verified, report only observations for the requested model. Without comparable isolation and metering, no equal-budget advantage can be claimed. Phase A tested the measurement procedure alone. The [engineering receipt](acceptance.md) records the outcome.
