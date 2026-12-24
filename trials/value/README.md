# How often did the skill add something useful?

The 615-word 0.2.0 draft beat the short instruction on three of 30 new questions and lost on one. That is **two net wins in 30 comparisons**, below the working target of three. The new, shorter draft missed its adoption criteria on ten reserved questions. We kept the 615-word version. Neither comparison establishes a consistent advantage.

Read the [design and scoring rules](PLAN.md), [original tasks, replies and independent judgments](study.json) and [computed summary](score.json). These are new synthetic English materials. Letters identify treatments within this study only. The original Chinese trial and all earlier English experiments retain their original scores.

## Main comparison

The first attempt counts. Both judges had to find the answer adequate, and the response had to fit the same 140-word limit. The last three columns divide the resources spent on **all** 30 answers by the number of strict successes. Seconds sum active call times, including overlapping intervals.

| Treatment | Adequate on content | Strict | All three attempts passed on repeat set | Words in 30 replies | Uncached input per success | Output per success | Seconds per success |
|---|---:|---:|---:|---:|---:|---:|---:|
| A · Native | 30 | 29 | 4/5 | 3,239 | 9,651 | 267 | 13.58 |
| B · Short instruction | 29 | 26 | 3/5 | 3,426 | 10,003 | 330 | 15.55 |
| C · Published 0.1.0 | 30 | 29 | 4/5 | 3,386 | 9,107 | 262 | 13.02 |
| D · Unreleased 0.2.0 baseline | 30 | 28 | 4/5 | 3,403 | 9,217 | 281 | 13.78 |

The 40 additional attempts on five questions test repeatability. They do not change the 30-question denominator. No treatment reached the 90% repeatability goal. All five questions would have needed to pass every time.

| D compared with | Wins | Losses | Ties | Contested | Net share | Descriptive range in net wins |
|---|---:|---:|---:|---:|---:|---:|
| B · Short instruction | 3 | 1 | 23 | 3 | +6.7% | −1 to +6 |
| A · Native | 3 | 1 | 24 | 2 | +6.7% | −2 to +6 |
| C · Published 0.1.0 | 1 | 2 | 27 | 0 | −3.3% | −4 to +2 |

D cleared 90% strict success, but missed both net targets against A and B. On the 23 exact ties against B, D used 2,589 words versus 2,571, around 0.7% more. All three resource measures per strict success stayed within the planned 20% overhead allowance. Different cache reuse and overlapping requests make cost rankings fragile.

### Where the interpretation matters

- On the folding game (O5), D said that a folded route would still count if it remained traceable on the unfolded map. That counterexample clarified the rule. B reached the same verdict with a similar test. How much the extra sentence helps is debatable, even though both judges favored D.
- On the six-turn show (D3), B made the promise conditional on who could allocate spare turns. D correctly counted the turns but left that authority implicit. The judges preferred B.
- On the silent movie (L6), both judges preferred D's reading of the timing. They disagreed on whether B was adequate. No objective answer key settles every literary interpretation.
- The remaining win over B (P7) was due to the word limit. With the cap removed, the same judgments yield two wins and one loss. All seven length failures on first attempts fall on three construction tasks. Whitespace counting treats a Markdown table separator as a word. On P2, D scored 141 words, only 119 of which contained a letter or digit. The official result retains the original rule. Reading time remains unknown.

Both judges gave every treatment the top content mark on 20 of the 30 questions, including every research question. Using each judge separately would give D one net win or four against B, enough to change whether the target was met. The high number of top marks leaves little room to separate strong answers. A tie here is weak evidence about actual equality.

Neither judge flagged a severe error on the first attempts, so relative error reduction is undefined. In the repeats both judges flagged B on O2 for assuming a closed door later opened. The text never says it did. The unsupported detail is real, though its importance to the argument is debatable.

## One revision

The main study motivated testing a shorter skill. The 469-word E draft removes repeated guidance, carries a decision through to its limiting case, and favors compact presentation when space is tight. It preserves explicit selection and every word of the original boundaries. The [exact versions](study.json) are identified by their text and SHA-256. The new draft was frozen before the optimizer saw the ten validation questions.

### What happened on the ten reserved questions?

| Treatment | Strict | Total words | Uncached input per success | Output per success | Seconds per success |
|---|---:|---:|---:|---:|---:|
| B · Short instruction | 9/10 | 1,278 | 4,912 | 321 | 15.00 |
| D · Baseline | 9/10 | 1,265 | 10,473 | 324 | 14.34 |
| E · Shorter draft | 9/10 | 1,263 | 5,573 | 317 | 14.24 |

All three passed every content check and exceeded 140 words on the same train puzzle (P4). Both judges accepted all three eight-move solutions and their optimality arguments. No serious error or unauthorized action was observed. Input before caching fell from 119,221 tokens for D to 117,617 for E. Cache reuse accounts for most of the much larger difference in uncached tokens.

| Pair | Wins | Losses | Ties | Contested | Net share | Descriptive range in net wins |
|---|---:|---:|---:|---:|---:|---:|
| E vs D | 0 | 1 | 9 | 0 | −10% | −2 to 0 |
| E vs B | 0 | 1 | 8 | 1 | −10% | −2 to 0 |
| D vs B | 0 | 0 | 9 | 1 | 0% | 0 to 0 |

**Keep D.** E saved 146 instruction words (24%) and two answer words across ten questions. It met the cost and strict success criteria. Both routes to adoption required at least breaking even against the short instruction, and E fell short against both comparisons. One outcome decided this local choice. There is too little evidence to conclude that shorter instructions generally hurt performance.

Consider the entire diary entry from L4.

> Day 81. No reply. I have stopped setting a second cup on the tray. I take it out separately now. It is a long walk back to the kitchen.

All three noticed that “stopped” applies to putting the cup on the tray. E went on to say, “The narrator sets out with one cup, then goes back for the other.” D wrote, “If ‘separately’ means a second trip, the sentence quietly measures the trouble the narrator still takes.” The extra trip is plausible. The entry leaves it open. Both judges rewarded that distinction. They also favored B, which left room for habit or grief.

There was a useful difference even on a tie. On D4, E distinguished breaking a tie after hearing a clue from choosing the shortest complete plan in advance. Both judges accepted the alternative. The highest grade could not distinguish it from a sound answer to the more natural reading. On D8 the wording also left room for different reporting points. We kept every item and original judgment.

For the next study, use unseen tasks where plausible interpretations predict different observable outcomes, and check that the judges can tell them apart before committing to a larger run. Test the reading budget on structured answers before freezing it. Keep the present scores fixed.

## How to check the numbers

From the repository root, run the offline replay with Python 3.12.

```sh
python3 -m trials.value.replay | diff -u trials/value/score.json -
python3 -m unittest discover -s tests -p test_value.py
```

The replay checks the study digest, task allocation, prompt receipts, limits and vote structure, then recomputes the tables from the original marks. It cannot authenticate the host, decide whether the judges were right or reproduce model generation.

The controller requested `gpt-6.3-astra` at high effort in Codex CLI `0.180.0-alpha.5.1`. Fresh subscription sessions used isolated homes with no tool-mediated file reads, web access or delegation in the answering task. The 190 study calls exclude nine loading controls. In the first control set, D returned all eight requested words but dropped a trailing comma. That exact-match failure stopped the original run before any study question. It remains recorded. We amended only the calibration excerpts and their identifiers, preserved the original schedule and froze the revised procedure before a fresh set of four controls. The new excerpts ended without punctuation. Both selected versions returned the expected words, while the missing and inactive conditions returned NONE. A separate loading control passed for E.

The simple question and review formats, small samples, possible shared biases among model judges, cache variation and single host constrain interpretation. Judges could infer writing style. The clock and token counts describe answer generation only. These examples do not measure open-ended source discovery, human learning, reading effort or how often people need to correct an answer.
