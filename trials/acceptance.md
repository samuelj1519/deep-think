# Revision 4 engineering acceptance

2026-12-23 · [Trial results](results.md) · [Loading checks](loading.md) · [Translation notes](translation.md)

The following sign-offs cover the **original Chinese trial**. Reviewers checked whether the team followed its plan and reported the evidence accurately. The current English edition was outside the signed scope. Acceptance established neither a deployment decision nor a demonstrated benefit for users.

DevNorm 2.7.2 project `dt4-ayaoudkf` recorded the plan and candidate separately for each phase. This summary was written after sign-off and falls outside the frozen material.

| Historical receipt | [DT4-A · Evaluation](plan-a.md) | [DT4-B · Skill and trial](plan-b.md) |
|---|---|---|
| Plan revision and independent pre-review | 1 · `prev-ec6f1ac0` | 1 · `prev-d955de99` |
| First review, failed | `rev-a273eaaf` | `rev-1e785739` |
| Candidate for repeat review | `0e4a87dee46361e6` | `481f3e40f2e08c8d` |
| Independent repeat review | `rev-b8ca0356` · PASS | `rev-7dd868f4` · PASS |
| Tests passed on clean copies | 59 | 73 |
| `dn report check` | `deliveryVerdict=pass` | `deliveryVerdict=pass` |

## What changed after review

**Phase A.** Combining events from different turns or accepting conflicting budgets could produce false successes. The team reproduced these errors with reordered events, duplicates, protocol changes, and nearby valid cases. After the fix, rescoring all four pilot answers left the conclusions unchanged. Phase B began only after A passed.

**Phase B.** The reviewer verified the export, synthetic behavior checks, comparisons, and cost calculations. Three reports were corrected to clarify error attribution, sensitivity to cost assumptions, possible clues to arm identity, and how to count discovered skills. The skill, questions, answers, scoring criteria, and scores stayed fixed. Fresh, separate home directories resolved a configuration conflict during verification.

## Scope and limits

Three isolated collaboration sessions using herdr and agy covered pilot calibration and cost definitions, a stress test that reversed an underlying premise, and blind assessment of the two B7 responses with and without a draft. The team closed the sessions, removed temporary installations, and verified that the regular configuration and skill entry points retained their fingerprints.

Build, validation, privacy, regression, guardrail, unit, and offline replay checks passed in the original review. All 51 changed files matched the accepted candidate byte for byte. Two live calls lacked valid receipts and remained in the main trial denominator. See [offline replay](README.md) for what can be recomputed today.
