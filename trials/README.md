# Reproduce the trial scores

The [original trial](results.md) used Chinese prompts, answers, and skill text. The [English translations](translation.md) let you inspect the cases and recompute scores from the recorded judgments. All times, token counts, and judgments describe the Chinese runs. Testing the current [Deep Think skill](../SKILL.md) requires a fresh experiment.

The registered plans preserve the source layout used during the experiment. For the current installation, follow the [installation guide](../docs/install.md).

## Offline replay

Run these commands from the repository root with Python 3.12. They need no account or network. The first prints anonymous pilot answers. Both comparisons should produce no diff.

```sh
python3 trials/bench.py blind trials/pilot/run.json
python3 trials/bench.py score trials/pilot/run.json trials/pilot/labels.json | diff -u trials/pilot/score.json -
python3 trials/compare.py trials/evidence/four.json trials/evidence/four-labels.json \
  trials/evidence/cut.json trials/evidence/cut-labels.json | diff -u trials/evidence/comparison.json -
python3 -m unittest discover -s tests -p 'test_trial*.py'
python3 -m unittest discover -s tests -p 'test_comparison.py'
```

Each question has two variants. A strict success requires both to pass blind review with valid, in-budget records. Missing answers and judgments stay in the pair denominator. The [comparison](evidence/comparison.json) separates closed and open questions and reports the shortened skill as a separate experiment.

## What the pilot checked

[Phase A](plan-a.md) tested the scoring procedure. An earlier keyword check awarded 14/14 to a string of reasoning terms with no answer. An independent contributor supplied a [promotion problem](pilot/problems.json) and expected prices of 50 yuan for unlimited uses and 60 yuan for one use. A separate reviewer saw only the questions, criteria, and anonymous answers.

Of [seven calibration answers](pilot/traps.json), `r7`, `p0`, `x3`, and `m8` addressed how to secure a stack of paper without tape. The rest answered `f0a`. The [blind judgments](pilot/checks.json) accepted two workable methods and two valid phrasings. They rejected empty agreement, refusal, and an arithmetic error dressed up in technical language.

All four [pilot sessions](pilot/run.json) finished with zero recorded tool events. The [labels](pilot/labels.json) yielded these [scores](pilot/score.json).

| Arm | Strict pairs | Uncached input tokens | Wall time |
|---|---|---|---|
| Native | 1/1 | 22,061 | 12.82 s |
| Short prompt | 1/1 | 22,113 | 11.90 s |

One easy pair cannot establish an advantage or estimate statistical power.

## Optional new trial

A live run consumes ChatGPT subscription quota. Use an authorized budget, a trusted isolated host, and fresh self-contained synthetic questions. Reserve published cases for replay and debugging. Follow the [evaluation protocol](../docs/research/acceptance-v4.md) and fix independent criteria before running.

Use a JSON object mapping paired IDs such as `f1a` and `f1b` to questions. Choose a new output directory and unused filenames. These commands illustrate the two pilot arms.

```sh
python3 trials/bench.py run NEW_PROBLEMS.json NEW_DIR --arms native short --seed 4401 --jobs 2
python3 trials/bench.py blind NEW_DIR/run.json > NEW_DIR/answers.json
```

Give only the questions, criteria, and anonymous answers to a reviewer who neither wrote nor answered the questions. For each random ID, record a boolean `pass` and a nonempty `reason` in `NEW_DIR/labels.json`. Omit unresolved judgments. Freeze the labels before revealing the arms. Wording may still give clues.

```sh
python3 trials/bench.py score NEW_DIR/run.json NEW_DIR/labels.json
```

The runner saves the allocation, prompts, final answers, usage, and tool event types. Failed calls retain the error type. A `start.json` without a `result.json` means the outcome is unknown. Investigate before any retry. Digests detect accidental edits but cannot authenticate a rewritten record.

`wall_seconds` counts overlapping intervals once per arm and question type, including waits and objections. `attempt_seconds` sums elapsed times. Separate review, development, and subscription costs are outside these figures. See [loading checks](loading.md) for the limits of host isolation.
