# Reproduce the trial scores

Start with the [follow-up pilot](distinction/README.md). It traces the few cases where the native agent and the current skill differed across a conversation. [Replay it offline](distinction/README.md#replay) to check strict passes and disputed judgments separately.

The [paired English study](value/README.md) compares the native agent, a short instruction and two skill versions on fresh tasks, then checks one revision on reserved questions. See its [scoring rules](value/PLAN.md) and [offline commands](value/README.md#how-to-check-the-numbers).

Both English studies used the exact text released as v0.2.0 under label D. Their reports describe the version at the time of testing. The letters refer to treatments within each study. Replay both comparisons from the repository root with Python 3.12. No network or model account is needed.

```sh
python3 -m trials.distinction.replay | diff -u trials/distinction/score.json -
python3 -m trials.value.replay | diff -u trials/value/score.json -
```

No diff means the stored judgments reproduce the scores. The replay cannot verify that a judge was right or predict a person's experience. Use fresh cases for new comparisons.

## Original Chinese study

The [original trial](results.md) used Chinese prompts, answers, and skill text. The [English translations](translation.md) let you inspect the cases and recompute scores from the recorded judgments. All times, token counts, and judgments describe the Chinese runs. The English studies above used separate questions and evaluated the [current skill](../SKILL.md).

The registered plans preserve the source layout used during the experiment. For the current installation, follow the [installation guide](../docs/install.md).

## Offline replay

For the earlier study, the first command prints anonymous pilot answers. Both score comparisons should produce no diff.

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

The live collection commands were retired. The [original design](../docs/design-v4.md) and [evaluation plan](../docs/research/acceptance-v4.md) describe the earlier work.
