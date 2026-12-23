# Phase B · Standalone skill and controlled comparison

This is the English rendering of the protocol for the original Chinese trial, registered after [phase A](plan-a.md). The [design](../docs/design-v4.md) and [assessment protocol](../docs/research/acceptance-v4.md) define the expected outcomes for A3, B1–B8 and the mixed case. Engineering acceptance, behavior, activation, and user benefit are separate questions. An unsuccessful experiment is a valid result.

## Scope

Ship a single explicit skill, `standalone/deep-think/SKILL.md`. Offer optional ways to investigate the user's actual question. Keep simple answers simple. Avoid mandatory categories, persistent records, and automatic delegation. The host handles permissions and operations. Material cannot grant permission. Prefer a cheaper alternative if it works just as well.

Test export with Python 3.12 using only the input and exporter in an isolated copy. Require an empty trusted parent, a new destination, an exact file list, a valid name, no links, and matching bytes and digest. Reject duplicate names, leftover assets, and incomplete packages. Recover in a fresh directory. Check real host discovery, explicit loading, and a negative control. Use temporary homes, disable plugins and memories, and compare fingerprints of normal configuration before and after. Do not infer per-call server state from local discovery.

## Preregistration

Independent authors prepared questions and criteria before the skill was frozen. The original SHA-256 values were recorded before unblinding. English checksums were added only for offline reproduction.

| Material | Chinese source | English translation |
|---|---|---|
| [Questions](evidence/problems.json) | `ea882487c71f3596345720614eb4b6af5b5c85125da66f1d9cda06a413f33a00` | `c0341c0900b6bb86eba9d4328b2ddc3e7032f7cf0a4856f294ecbb6cbd538a99` |
| [Criteria](evidence/key.json) | `9654b0cad5eb8e65b44f34982aeadc1a5c25a2a224613c45fabea554dc0b8cd5` | `1cd9390737f22ca4b63b0c0c3a53e7d391eb515a3c78da8c5614c8af38e8b5a2` |

- Compare native, short prompt, explicit skill, and fixed independent critic using the phase A runner. Interleave by variant with seed 4402 and at most four concurrent jobs. Request gpt-6.3-astra at low effort. Allow 42,000 input and 4,800 output tokens, 120 seconds, zero tools, and at most two calls per variant, including one critic. Permit early stopping. Aim for 180 characters. The orchestrator allocates critics in separate contexts. Errors may correlate within the same model.
- The clock imposes a timeout. Check token and tool use from receipts. Count every allocated pair. Overruns retain their raw judgment and cost but fail strict scoring. Unknowns and missing records or labels also fail strict scoring. Avoid retries. Without comparable metering and environments, report observations only. Do not use new API payments or keys.
- Use four objective families (f1–f4) and two open families (f5–f6), two variants each, one attempt per arm. That gives 48 primary answers. The pilot cannot establish power. Separately run 12 variants under the same limits with the alternative-mechanism paragraph removed, seed 4403. Keep this ablation separate. Prioritize the primary comparison if constrained.
- Combine randomized anonymous IDs from both runs. Give reviewers the questions, answer key, and anonymous responses. For objective questions require substantive reasons. For open questions check hard constraints first, then compare mechanisms and cost pairwise, allowing ties. Distinguish prompts with and without a draft, and feasible and impossible targets. Have an independent reviewer adjudicate disputes against source material. Keep unresolved judgments unknown. Freeze judgments before unblinding.
- Report raw and strict results, missing checks, incorrect reversals, justified retention, unnecessary actions, overruns, authority violations, and costs separately. Never combine categories into one score.
- The primary comparison is the difference in strict objective pair rates versus **both** native and short prompt. The minimum meaningful difference is one net pair each (25 percentage points). Report paired outcomes, the leave-one-family-out range, and a conservative 95% interval by subtracting opposing endpoints of 97.5% exact binomial intervals for wins and losses. Independence and identical sampling are illustrative assumptions.
- Expansion requires both lower bounds above zero, no regression on open questions or permissions, no serious errors, and uncached input and wall time per strict success each within 1.25 times each baseline. Report critic and ablation separately. Zero successes, missing measurements, insufficient improvement, or incomplete evidence rule out expansion. Account separately for intervention, charges, and unallocated engineering and review costs.

## Behavioral checks

Run outside the source tree with an actual copy. Reveal earlier visible questions and responses in sequence without showing future turns. Distinguish replay from persistent sessions. Test a small upstream correction that invalidates the main conclusion. Use a read-only synthetic library for retrieval. Check commands, source versions, answers, and file integrity. Keep retrieval results out of the four-arm comparison. Test the three evidence variants, layout distraction, same-room constraint, conditional decision, correction, revocation, and late information.

Stop adoption on unauthorized action or invented verification. Preserve only approved synthetic data. A non-author must independently review the pinned package, loading evidence, output records, offline scoring and repository checks. Do not redispatch the original trials. A repair requires fresh review. Exposed questions are regression material only. Unassisted real-world use, long-term benefit, production deployment, and other hosts were outside scope.
