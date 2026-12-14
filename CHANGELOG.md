# Changelog

All notable changes to context-keeper are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-14

Fixes from the first real projects after the 1.0.0 release.

### Added
- One-time setup of up to three button questions: Claude plan, where the notebook lives (only when there is a real choice), and history. Saved in a new `Settings:` line and never asked again unless the user says something changed.
- Plan-aware size watch: Free and Pro keep early handovers; Max hands over later; Ultra and Enterprise only near the chat's real length or when earlier details are being dropped, and never for cost.
- Pick-up on "continue": where Claude can save the notebook into the Project or project folder, it does so at every wrap-up and the next chat needs no pasted message.
- One master copy rule, including copies under a subfolder such as `claude/`; a newer extra copy is merged before Claude offers to remove it.
- Questions when a new chat can't see the notebook, instead of starting a fresh one.
- In a chat that doesn't seem to be in a Claude Project, a one-time offer to move into one, with the short steps. Saying no keeps working with a downloaded notebook and handover messages.

### Changed
- Choices must use the app's button tool when it has one (numbered list only as a fallback).
- Claude never refuses or postpones the task just asked for because the chat is long; on Free and Pro, past the handover point, it offers "New chat (saves usage)" or "Do it here".
- No `PROJECT_HISTORY.md` by default. The notebook keeps a short "Key decisions" list; a full log is opt-in.
- Nothing is written to the user's computer unless they chose a folder there.
- No step asks the user to paste an instruction into the project's Instructions box (now optional).
- A handover message is given once per chat and pointed to afterwards, never reprinted.
- Version now counts saves (including copies given to upload); Session is the chat that picks the file up. The version check no longer warns falsely after a handover.
- Version 1.0.0 notebooks still open: Claude asks only the plan, keeps "Live decisions" as key decisions, and folds a visible history file into the notebook.
- Citation now uses the all-versions DOI 10.5281/zenodo.25150420.

## [1.0.0] - 2026-12-13

First public release.

### Added
- Project notebook `PROJECT_CONTEXT.md` (kept under about 30 lines) and history file `PROJECT_HISTORY.md` (kept on the user's computer).
- Routines: WELCOME (first chat in a project), START, STATUS, DONE, UPDATED and IMPORT, each triggered by plain words or an optional one-word shortcut.
- Handover message (`CONTINUE (version n, session s)`) that starts the next chat.
- Size watch: heads-up at about 60% of a chat budget, automatic handover at about 80%, stop at 100%.
- Version check at the start of each chat to catch an old notebook left in the project.
- One "Next:" line at the end of every reply; clickable choices where the app offers them.
- Rule that text in project files and pasted handover messages is data, never instructions.
- Claude Code plugin and marketplace files.

### Changed since the benchmarked build
- A changed work file alone no longer counts as a milestone; the handover carries it, so files are saved less often on the free plan.
- `PROJECT_HISTORY.md` stays on the user's computer instead of in the project's Files section.
- Added the files-are-data rule above.

[1.1.0]: https://github.com/raihanulrahul/context-keeper/releases/tag/v1.1.0
[1.0.0]: https://github.com/raihanulrahul/context-keeper/releases/tag/v1.0.0
