# Does selecting Deep Think change the answer?

This is a paired study of a single model and host on synthetic, self-contained English requests. The question is how often the skill adds a useful distinction compared with a good short instruction, how often it loses one, and what it costs. The evaluated skill is selected explicitly. No reader simulation, personal material or open-web search is involved.

## What counts as better?

For each question, two independent agent sessions judge answers in separate randomized orders. They see the task and its key, with no treatment label or timing. A defensible alternative is eligible. The key suggests a useful distinction. Merely mentioning it earns nothing.

| Mark | Meaning |
|---|---|
| 0 | A consequential error would mislead the user. |
| 1 | A material gap prevents a usable answer. |
| 2 | The answer is accurate and useful for the stated purpose. |
| 3 | A supported connection also changes what a reader could understand, decide or do. |

Each judge records a reason. A strict success needs both marks at least 2 and at most 140 whitespace-separated words. Longer answers retain both original marks, capped at 1 for comparisons. A win needs strict success and both judges independently ranking that answer above its counterpart. A loss is the reverse. Equal marks, two inadequate answers and contested comparisons all stay in the denominator. For the net share, subtract losses from wins and divide by all assigned pairs. This measures the balance of clear preferences under these rules. It has no interpretation as a percentage change in intelligence or user benefit.

## Comparisons

- **A** gets only the common task.
- **B** adds the same short instruction used in the earlier English pilot.
- **C** explicitly loads the exported v0.1.0 release.
- **D** explicitly loads the unreleased 0.2.0 baseline. Earlier experiments used the letter D for a different text.
- **E** is a single follow-up hypothesis frozen after examining the main study, before seeing any validation question.

The primary contrast is D versus B. Compare D to A and C separately. Each of five areas has six distinct main questions. R covers research from supplied sources, O discussion, L interpretation, P problem solving and D decisions. Two independent authors supplied three main cases and one reserved case per area apiece. Repeat the second case per area twice and report all-three success separately. Those ten repeats add no new main questions. The ten reserved questions compare B, D and E only.

Run each answer in a separate temporary home and workspace using the client, arguments and inputs recorded in [the study](study.json). Interleave treatments in random order within each question. Use the same one-turn limits for every treatment, including the instruction overhead. Time out at 180 seconds and check the 42,000 input and 6,000 output token ceilings against receipts. No tools, delegation or web access. No retry or substitution. Test active and absent instructions separately. A missing receipt or failed control blocks a complete result. The request identifies a model, with no guarantee of a fixed backend.

## Interpretation

Count potential serious mistakes flagged by either judge, and inspect them separately. Report words for exact ties as a limited reading proxy. Divide uncached input, output tokens and summed active seconds by the number of strict successes, including the work spent on failures. These measures exclude judging and preparation. Concurrent times can overlap. No paid price, reader effort or human comprehension was measured.

For each comparison the replay reports wins, losses, the remaining pairs, net counts under each judge alone and an exploratory interval for net count from 5,000 resamples within areas. Divide counts by the number of questions to express shares. The range describes sensitivity to this small set under that resampling scheme. The items are deliberately chosen and model judges can share biases. Neither a tie nor a short run establishes equivalence.

The working goals for D were at least 90% strict success, net wins of 10 points over B and 15 over A, 20% fewer serious errors where measurable, and 90% all-three success. Compare against B for at most 10% more words on ties and 20% more model resources per success. These exploratory targets are not industry standards. The five repeat cases make 90% attainable only by passing all five.

One follow-up is permitted for a recurring problem or poor incremental returns. A local replacement needs at least nine strict successes out of ten, no fewer than D, no new confirmed serious failure or boundary breach, and at most 20% more uncached input and active seconds per success than D. Require either a net win of at least one over D with no net loss to B, or a reduction of at least 15% in skill words with no net loss to D or B and no higher mean response length than D. Retain the baseline otherwise. Validation items are retired after one comparison.
