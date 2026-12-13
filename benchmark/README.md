# Benchmark files

Scripts and outputs behind [docs/benchmark.md](../docs/benchmark.md). These are not part of the skill and are not included in the release ZIP.

- `scripts/simulate.py`: simulation of 12 claude.ai project chats for context-keeper and Planning with Files. Reads only local files; no network access.
- `scripts/summarize.py`: prints the summary tables from `results.json`.
- `results/results.json`: numbers from the reported run (13 Dec 2026).
- `results/token_summary.md`: the printed summary.
- `results/ck-sim-files/`: every file context-keeper kept in the simulation, chat by chat.

Requires Python 3 and nothing else. See [docs/benchmark.md](../docs/benchmark.md#reproduce-it) for how to run it.
