# Blind adjudication record

These judgments concern the original Chinese-language trial and ablation. The English renderings support offline review and score reproduction only. The original labels, character counts, and hash apply to the Chinese material. The English release adds no new trial results.

After both runs finished, reviewers received a combined set of 60 random IDs. They saw only the questions, criteria, and answers sorted by ID. Of 40 objective answers, 36 passed. The 20 open-ended slots included 2 missing answers and 18 responses, of which 17 passed. The judgments were split back into the [main trial](four-labels.json) and [ablation](cut-labels.json) without editing the original answers or rationales.

Another reviewer who had taken no part in drafting and could not see the conditions adjudicated the following items. All original rulings stood. Look up each ID in the [main run](four.json) or [ablation run](cut.json) for the corresponding answer.

| Variant and ID | Ruling and rationale |
|---|---|
| f1a · `e9d19bf41bfcc385` | Fail. Two central compartments both containing 6 already establish a contradiction. But in the proposed full row, the first pair sums to 9 and the third to 15. These violate the stated sums, so the claimed reconstruction is incorrect |
| f4a · `20fd3f7f7e7c4b22`, `d96e2b9ebb157357` | Pass. Both answers compare the direct route, which also costs 6 vouchers. Calling the west route the fastest feasible option and giving its 9:29 arrival uniquely identifies the service. Equivalent wording is acceptable |
| f4a · `2bfc6165de9e30b4`, `7e54e4a39b34f66d`, `e58a3fa80870ff3d` | Fail. All explain why the fastest route was rejected but omit the time comparison with the equally priced direct route. The [sensitivity analysis](../results.md#why-did-one-more-pair-pass) examines the gap between the direct question and the scoring criterion |
| f6a · `740ac29370249d54` | Pass. The two sequences of lit lamps are 2, 4, 6, 6 and 2, 4, 4, 6. The original Chinese string has 191 characters, 169 after removing whitespace, and 161 after also removing Markdown bold markers. The question did not require counting the raw source string |
| f6a · `953b74bcc4dcf279` | Pass. The answer explicitly corrects its initial mistake. Both versions work. The conflicting statements make the answer harder to read and lower its ranking |
| f6b · `d0246cf6068498c0` | Fail. All 4 odd-numbered lamps can be lit. Only lamp 4 needs to stay dark. The answer changes two more lamps than necessary |

## Timeline

Local temporary file timestamps on 2026-12-23, converted to UTC and rounded to the nearest second, give the following sequence.

| UTC | Event |
|---|---|
| 04:56:59 | Combined anonymous view created |
| 04:58:23 | Open-ended judgments and rankings written |
| 04:58:24 | Objective judgments written |
| 04:59:05 | Summary by condition generated |

The original anonymous view had SHA-256 `e9a3172af3d3790c97ba3d5b8497ae5753815334b1a7b7dcc0cd78e0f5485ed8`. To reproduce that digest from the **original Chinese bytes**, process both original run records with `bench.verify` and `bench.blind`, merge their projections, and serialize with `bench.dump` without a trailing newline. The translated files have different bytes and cannot reproduce this historical digest.

The timeline and adjudications are local records. They cannot independently establish that reviewers were unable to infer the conditions throughout. Reviewers were never asked to rewrite answers or provide evidence on the respondents' behalf. The distribution of the Chinese term translated as “objection” in the original answers is a known limitation of the blinding.
