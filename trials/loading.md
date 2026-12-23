# How the original skill was loaded

These checks used the **original Chinese skill**. Quoted instructions and completions below are translated. For the current English file, see the [installation guide](../docs/install.md) and [translation notes](translation.md).

## Test environment

The trial used Codex CLI `0.180.0-alpha.5` with requested model `gpt-6.3-astra`, low reasoning effort, and ChatGPT sign-in. Each session had a fresh temporary `HOME` and working directory. User settings, project instructions, memory, plugins, subagents, and web search were disabled or ignored. The host kept `CODEX_HOME` for sign-in. No credentials were copied.

Only the skill arm received `.agents/skills/deep-think/SKILL.md` under its temporary home. Its prompt began with `$deep-think`. The native, short-prompt, and opponent arms had no candidate file. The main trial used a byte-for-byte copy of the independent export. Behavior checks read the export directly.

## Positive and negative controls

| Check | Observation | What it shows |
|---|---|---|
| Discovery with `debug prompt-input` | Excluding the request itself, the empty directory showed no candidate. The installed directory showed one, confirmed independently. | Count distinct skills, since name and path may both match. This diagnostic did not expand the body and used different options from `exec`. |
| Test code via the trial's `exec` entry point | A test-only copy instructed the model to return `DT4-18206` when asked for the code. It returned that code. The empty control returned `NONE`. Input was 11,626 and 10,998 tokens respectively. | Information absent from the question reached the answer. The test code never appeared in the trial copy. |
| Completion from the unmodified skill | Asked for the phrase after “When every option seems blocked,” the model supplied “separate the goal from the usual method.” The empty control returned `NONE`. Input was 11,647 and 11,035 tokens respectively. | A fresh session recovered wording beyond the filename and prompt. Neither this check nor the code check recorded a tool event. |

## Original file fingerprints

The following SHA-256 values identify the bytes used in the Chinese runs. The English file has its own digest.

| Original input | SHA-256 |
|---|---|
| [Full skill run](evidence/four.json) | `647f0c9981175ae56d064c872aad4e2e9b5e5490f0cf9e5cbed1fd7558c530b1` |
| [Ablation run](evidence/cut.json) with the entire “When every option seems blocked” line removed | `f80358ec932f2a4e477d7166fd0ca8b166257e3bd495874fdf3e760edd0f4dee` |

These controls support loading through the local host. Input length cannot establish whether the model followed the guidance. The trial could not verify an immutable server snapshot on every call or audit hidden context, storage, or background access. The observations do not isolate a causal model effect.
