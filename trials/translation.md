# Interpreting the English trial archive

The original synthetic trial ran **in Chinese**. The published English rendering supports inspection and offline scoring. It does not establish the English skill's performance.

The questions, answers, critic notes, judge rationales, and controlled source documents were translated, including intentional errors and empty responses. Repeated text uses the same translation. Prompts and transcripts were reconstructed from these translations. File references in read-only command output still name the synthetic files. Tool commands, IDs, arms, outcomes, timings, token usage, and failed attempts retain their recorded values. The original character limits and measurements describe the Chinese text. Word counts and stylistic clues can differ after translation.

Each translated run carries a `translation` field identifying the original language and original record digest. The outer digest covers the translated record. The `skill` field continues to identify the **actual Chinese input**. Original data and pre-registration hashes cannot be reconstructed from translated text. The English copies have their own checksums. Replaying the comparison reproduces the recorded scores, not model generation.

| Input | SHA-256 |
|---|---|
| Chinese skill used in the trial | `647f0c9981175ae56d064c872aad4e2e9b5e5490f0cf9e5cbed1fd7558c530b1` |
| Chinese ablation | `f80358ec932f2a4e477d7166fd0ca8b166257e3bd495874fdf3e760edd0f4dee` |
| English v0.1.0 release skill | `c74c000aeabd3e03c03a771f964406b85e609b199b304453a49dd53b6088f3e8` |
| English copy without the alternative-mechanism bullet, for comparison of file contents only | `7918e47c10e4e026741aa6f02740a7b1158629d6d708d3f0f9ac1a3e92315f88` |

The English release makes the authorization and safety boundaries explicit. To measure performance, prepare unseen English cases, set an appropriate English response budget, and run a new controlled comparison. Do not reuse these public answers as a blind test.
