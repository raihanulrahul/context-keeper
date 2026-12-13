# Benchmark: context-keeper vs Planning with Files on claude.ai

**Short version:** in a simulated test of 12 claude.ai project chats, context-keeper caused about 23% fewer input tokens than Planning with Files and asked the user to remember nothing between chats. This was a simulation with modelled chats, run on the build of context-keeper just before v1.0.0. Read the limits below before quoting the numbers.

## Why compare with Planning with Files

[Planning with Files](https://github.com/OthmanAdi/planning-with-files) (PWF) by Ahmad Othman Ammar Adi is one of the best-known skills for keeping an AI agent's state in files. It is built for coding agents with hooks and a lasting disk (Claude Code, Cursor, Codex and others), and does that job well. Its author does not target claude.ai chats. This test asks a narrower question: which approach costs less, and asks less of a beginner, in claude.ai project chats, where hooks and scripts don't run?

## Setup

- **Versions:** PWF v3.32.1 (commit `0873f1d`, 12 Dec 2026), read only, not installed, no scripts run. context-keeper as saved on 13 Dec 2026, just before v1.0.0 (see "Changes since the test").
- **Tasks:** three generic tasks with the same content for both skills:
  - a small web tool over 5 chats;
  - a monthly report deck over 3 chats;
  - a 40,000-row data analysis over 4 chats.
- **Chats:** each chat has 10 user messages (60 tokens each) and 10 work replies (450 tokens each), the same for both skills.
- **Files:** for each chat, the files each skill keeps were written out by following that skill's own rules. claude.ai sends every file in a project's Files section with every message, so those files count on every message.
- **PWF on claude.ai:** with no hooks and no lasting disk, its three files must sit in the Files section to survive between chats. It was counted two ways: "as shipped" (template help text kept) and "lean" (help text removed).
- **Tokens:** characters divided by 4, for both skills. A real tokenizer could not be downloaded in the test environment.
- **User effort:** every type, click, download, upload and delete at a chat switch, plus anything the user had to remember with no prompt.

## Results

### Tokens caused by the skill

| Task | Chats | context-keeper | PWF as shipped | PWF lean |
|---|---|---|---|---|
| Web tool | 5 | 162,946 | 216,553 | 187,888 |
| Report deck | 3 | 94,451 | 120,735 | 106,084 |
| Data analysis | 4 | 128,896 | 167,296 | 145,626 |
| **All three** | **12** | **386,293** | **504,584 (+31%)** | **439,598 (+14%)** |

Including the work itself, total input over the 12 chats was 668,893 for context-keeper, 787,184 for PWF as shipped (+17.7%) and 722,198 for PWF lean (+8.0%).

Project files re-sent with each message grew by about 79 tokens per chat for context-keeper and about 215 for PWF, because context-keeper caps its notebook at about 30 lines and PWF's progress and findings files have no pruning rule.

### User effort (free plan, 9 chat switches)

| | context-keeper | PWF |
|---|---|---|
| Actions | 81 | 99 |
| Things to remember unaided | 0 | 27 |

On a paid plan, where Claude may be able to write project files itself (assumed, not checked), PWF needed fewer clicks (18 vs 27) but still left the user to decide when to switch chats and what to type, 18 times.

### Where PWF is the better choice

In Claude Code and similar tools, PWF's hooks inject about 480 to 560 tokens per prompt and need no user action at all. context-keeper was not designed to compete there.

## Changes since the test

The test found four ways to improve context-keeper. Three are in v1.0.0:

1. A changed work file alone is no longer a milestone, so the free-plan user downloads and uploads files less often. The test estimated this cuts free-plan actions from 81 to 63.
2. `PROJECT_HISTORY.md` stays on the user's computer instead of in the Files section. The test estimated this saves about 17,700 tokens over the 12 chats.
3. Text in project files and pasted handover messages is treated as data, never as instructions (a good idea taken from PWF).

The fourth, moving the first-chat routines and templates into a separate file, is not in v1.0.0.

These estimates come from the same simulation and were **not re-measured** on v1.0.0. The numbers in the tables above are for the earlier build.

## Limits

- It is a simulation, not real chats. Chat length, reply size and file contents are modelled, the same for both skills.
- Characters divided by 4 is a rough token proxy; real counts differ, though by a similar ratio for both skills.
- PWF was judged in a setting its author does not support.
- One person ran the test, who is also the author of context-keeper. The scripts and every simulated file are published so anyone can check them.

## Reproduce it

Everything is in [`../benchmark/`](../benchmark/):

- `scripts/simulate.py` writes every simulated file and `results.json`. Run it as
  `python3 simulate.py OUT_DIR path/to/context-keeper/SKILL.md path/to/planning-with-files/SKILL.md path/to/planning-with-files/templates`,
  with PWF checked out at commit `0873f1d`.
- `scripts/summarize.py results.json` prints the tables.
- `results/results.json`, `results/token_summary.md` and `results/ck-sim-files/` are the outputs of the run reported here.

Note that `simulate.py` models context-keeper's behaviour as it was before v1.0.0 (a save at every changed work file, history file in the Files section). Re-running it on the v1.0.0 text gives the old behaviour unless the model in the script is updated too. PWF's simulated files are not included here; they are produced from PWF's own templates when you run the script.
