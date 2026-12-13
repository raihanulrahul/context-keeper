# Changelog

All notable changes to context-keeper are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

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

[1.0.0]: https://github.com/raihanulrahul/context-keeper/releases/tag/v1.0.0
