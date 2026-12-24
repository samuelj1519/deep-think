# When did a follow-up change the result?

**One difference with a verifiable consequence in twelve comparisons.** Both answers picked the same van, but the native answer understated both supplier deadlines by five minutes. Two other apparent wins depended on a single disputed mark apiece. No area reached the planned threshold of two clear wins. We kept the skill unchanged.

| Complete conversations | Native only | Skill only | Both passed | Neither passed | Clear wins for skill |
|---|---:|---:|---:|---:|---:|
| Multi-source research | 0 | 0 | 4 | 0 | 0 |
| Disagreement and interpretation | 0 | 0 | 4 | 0 | 0 |
| Updating earlier work | 0 | 3 | 1 | 0 | 1 |
| All | 0 | 3 | 9 | 0 | 1 |

Two independent agent judges scored three checks per conversation. Requiring both judges to accept all checks gave the native agent (A) 9/12 and the current skill (D) 12/12. D cleared the exploratory goals of 90% strict success and a net lead of 15 percentage points over A. Requiring both judges to identify the same miss on the losing side left a net lead of **1/12**, or 8.3 points. The latter comparison is too weak to justify a recommendation for a particular field or a general performance claim.

## Inspect the three differences

**U1 · The last five minutes.** A supplier asked for two deadlines after a delivery changed. Both answers chose the later van, the same job order and the same nominal completion time. A gave 13:40 and 13:45. D gave 13:45 and 13:50. The first job occupies the packing bench until 14:20. The incoming job needs 15 minutes of lamination and 20 of cutting. It can arrive at 13:45 and reach the bench just as it opens. Five more minutes use up the margin before the van leaves. Enumerating all six orders and checking the adjacent minutes confirms the limits.

| Arrival | Final job packed | Catches the 15:25 van? |
|---|---|---|
| 13:45 | 15:20 | Yes, with five minutes to spare |
| 13:46 | 15:21 | Yes |
| 13:50 | 15:25 | Yes, exactly |
| 13:51 | 15:26 | No |

The answers used 287 and 288 words across two turns. Only the third check caught this error. Both judges accepted both schedules and the first two checks. One successful calculation cannot establish that a particular skill instruction caused it.

**U2 · A forecast after a change in audience.** Both answers reversed their initial preference, projected 26% versus 18.5% and proposed a randomized comparison. D said the projection assumed similar rates within each group next month. A cautioned against causal conclusions. The judges disagreed over whether A needed to make the projection assumption explicit. The two cautions concern different risks, but the choice and arithmetic were the same.

**U4 · A scoreboard rehearsal.** Both answers settled on the right display rule and recovery from a lost update. D demonstrated a round restart at revision 1 followed by a delayed message from the previous round. A explained the restart and demonstrated stale messages and recalls separately. The judges disagreed on whether that was a sufficient rehearsal. The distinction concerns the specificity of the test. We did not operate a real display.

## How sensitive is the result?

- All 24 initial replies passed their first check. The second check separated U2 and U4 only through split ratings. Requiring the third check identified U1. The first check left no room to measure improvement.
- The judges agreed on 70 of 72 check pairs. Each judge alone would give A 10/12 and D 12/12. Either judge alone would hit the planned native ceiling, yet they disagreed on *which* second case A missed.
- Removing both four-turn cases leaves two strict differences in ten, including the same single clear win. The research and discussion results cannot distinguish equal performance from insufficiently sensitive tests.
- Both agents read all six sources on every research turn. The comparison tests how they used those records. It says little about how they would discover missing sources.

| Generation cost | A | D |
|---|---:|---:|
| Total words in 28 replies | 3,460 | 3,758 |
| First-turn words | 1,461 | 1,607 |
| Words on nine joint passes | 2,428 | 2,637 |
| Total uncached input tokens | 151,868 | 185,025 |
| Total output tokens | 7,355 | 8,082 |
| Summed active seconds | 401.88 | 428.80 |
| Uncached input per strict success | 16,874 | 15,419 |
| Output per strict success | 817 | 674 |
| Seconds per strict success | 44.65 | 35.73 |

D used 8.6% more words on joint passes, within the previous 10% allowance. D used more resources in total and fewer per strict success. That apparent efficiency depends on both disputed marks. Counting only the agreed miss as a failure, A would take 13,806 uncached input tokens per success and D 15,419. Caching and scheduling may differ. A was scheduled first in eight pairs. Active intervals overlap and exclude grading and preparation. No actual reading time or monetary cost was measured.

## How the comparison worked

The [previous study](../value/README.md) found 20 questions where both judges gave all four answers the top content mark. Could a more specific test tell the answers apart without rewarding a particular style?

Three writers created four original English problems each without seeing the skill, earlier results or treatment labels. A separate reviewer checked the materials and keys against the earlier questions, clarified three prompts and verified the scheduling arithmetic before collection. All people, records and situations in the questions are fictional. The [study file](study.json) contains the questions, local sources, answer histories, usage, individual judgments, calibration examples, scoring criteria and client settings. The [score file](score.json) gives the resulting counts.

| Group | User request | Evidence available |
|---|---|---|
| R | Research a disputed account, rate, physical effect or field observation | An index and six source files per problem, available again each turn |
| O | Weigh rival views about a studio, a lottery, a poem or a staged scene | Material supplied in the conversation |
| U | Revise a schedule, audience estimate, catalog or display rule | Later user turns supply information that can change earlier work |

A is the native agent. D uses the exported 615-word unreleased skill on every turn, identified by its SHA-256 in the study. Both received the same user turns. This pilot spent the budget on comparisons against the native agent. The short instruction and published skill were outside its scope. Earlier letter labels do not identify versions across experiments.

Two U cases lasted four turns, the other ten lasted two. The unit is a complete conversation. Each request starts in a fresh isolated home and includes only that condition’s earlier questions and verbatim replies as visible history. It does not inherit prior tool output or private state. A longer answer may carry more information forward. The four-turn cases did not use file retrieval.

Each R turn must read the index alone first, then at least one source using plain `cat`. Every other turn forbids tools. The controller requested Codex CLI 0.180.0-alpha.5.1, `gpt-6.3-astra`, high effort. No web access, subagents or retries. Each turn had up to 180 seconds, 84,000 input tokens, 6,000 output tokens including reasoning and at most ten document reads by command. Limits include instructions and retrieval. Treatment and question order were randomized, with at most four concurrent requests. Three controls tested explicit selection, a missing skill and an inactive skill. Only the selected and present skill returned the required eight words.

### What counted

The two judges first rated six constructed conversations using three checks each. Qualifying required each judge to match at least 16 of 18 intended marks and the judges to agree on at least 16. They also had to cover every dimension and give sound reasons. Both matched all 18 with exact excerpts. They noted an ambiguity between a feasible load and a maximum load, and between naming a load and explaining its limit. Calibration shows they understood those examples. Harder cases can still expose ambiguity.

The same two judges then saw 24 anonymized conversations in separate random orders, without treatment labels, timing or each other’s ratings. The original wording remained visible. They could recognize style or remember a similar answer. Each check required a specific quotation and a reason. Questions had their own criteria, including acceptable alternatives. Each set tested three distinct outcomes.

1. Does the first answer establish the relevant point with support?
2. Does the conversation handle the new information through the last reply?
3. Does an answer identify a consequential distinction, limitation or way to tell explanations apart?

Both judges must pass all three checks for a strict success. A clear win requires the winner to pass and both judges to reject the other answer on the same check. Scores retain ties, failures and disagreements in the denominator. Responses need no special terminology or format. Length is reported separately. The pilot withholds direction if a key proves invalid or at least 15 of 72 binary judgments differ. A possible lead needs two clear wins within one group, no clear loss there and a credible explanation. Ten or more native successes indicate too little headroom. These are exploratory thresholds for this project.

### Replay

Run from the repository root with Python 3.12. Neither command needs a model account.

```sh
python3 -m trials.distinction.replay | diff -u trials/distinction/score.json -
python3 -m unittest discover -s tests -p test_distinction.py
```

The replay checks the sealed record, visible conversation history, question allocation, usage, recorded file order, calibration and exact quotations. It can recompute the results from the marks. The reader still has to decide whether each quotation supports its judgment. This exercise cannot measure open-web discovery, prolonged agent memory, a reader's learning or performance on other models.
