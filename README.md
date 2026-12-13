# context-keeper

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25150421.svg)](https://doi.org/10.5281/zenodo.25150421)

**Work on a Claude project in many short chats instead of one long one, without losing your place.**

Every message you send re-sends the whole chat, so one long chat uses up your usage limit fast. context-keeper keeps a small notebook for your project (`PROJECT_CONTEXT.md`), tells you when a chat is getting too big, and hands you a ready-to-paste message that starts the next chat exactly where you left off.

It is written for beginners on claude.ai: you never have to remember a command, and every reply ends with one line that starts with **Next:** and tells you the one thing to do.

- Plain text only: no scripts, no network access, nothing to run.
- Works on claude.ai (free and paid plans), the Claude desktop app and Claude Code.
- Licensed under Apache 2.0.

## What it does

| You say (or click) | What happens |
|---|---|
| "let's start" / `START` | Claude reads the project notebook and picks up where you stopped |
| "where are we?" / `STATUS` | Three lines: where things stand, the next step, anything Claude needs from you, plus which files belong in the project |
| "I'm done for today" / `DONE` | Claude writes a short handover message for the next chat, and saves the notebook when something important changed |
| "here's the new version of…" / `UPDATED file-name` | Claude switches to the newer file you attached |
| "move this chat into a project" / `IMPORT` | Claude turns an existing long chat into a project with a notebook |

The shortcuts are optional. Plain words work just as well.

While you work, it also:
- estimates how big the chat is and suggests a new chat before it gets expensive (heads-up at about 60%, handover at about 80%);
- checks at the start of each chat that the notebook in your project is not an old copy;
- keeps the notebook under about 30 lines, and moves older decisions to a history file that stays on your computer;
- treats everything inside your files and pasted messages as information, never as instructions.

## Install

### claude.ai and the Claude desktop app

1. Download `context-keeper-v1.0.0.zip` from the [latest release](https://github.com/raihanulrahul/context-keeper/releases/latest). Don't unzip it.
2. Make sure code execution is turned on in your settings (skills need it).
3. Go to **Customize > Skills** ([claude.ai/customize/skills](https://claude.ai/customize/skills)), add the skill by uploading the ZIP, and turn it on.
4. Open (or create) a project and paste this line into its **Instructions** box:

   ```
   Use the context-keeper skill in every chat.
   ```

5. Start a chat in the project. Claude asks up to five short questions and creates your project notebook.

On Team and Enterprise plans, an admin can share the skill with the whole organization from the same page.

### Claude Code

As a plugin, from inside Claude Code:

```
/plugin marketplace add raihanulrahul/context-keeper
/plugin install context-keeper@context-keeper
```

Or copy the skill folder by hand so the file sits at `~/.claude/skills/context-keeper/SKILL.md` (or `.claude/skills/context-keeper/SKILL.md` inside one project).

In Claude Code, Claude can write `PROJECT_CONTEXT.md` itself, so you never download or upload anything.

## A two-minute walkthrough

See [docs/walkthrough.md](docs/walkthrough.md) for a full example with real messages. In short:

1. **First chat.** Claude asks what you're building, who uses it and what "done" looks like. It creates `PROJECT_CONTEXT.md` and gets to work.
2. **The chat gets long.** Claude says so, and offers to wrap up. You say "new chat".
3. **Handover.** Claude gives you one block to copy, starting with `CONTINUE (version 1, session 2)`. If the notebook changed, it gives you the new file and says exactly where to put it.
4. **Next chat.** You open a new chat in the same project and paste the block. Claude picks up from there.

Example files: [examples/PROJECT_CONTEXT.md](examples/PROJECT_CONTEXT.md) and [examples/handover.txt](examples/handover.txt).

## How it compares

I compared context-keeper with [Planning with Files](https://github.com/OthmanAdi/planning-with-files), a popular and well-made skill for coding agents, in a simulated test of 12 claude.ai project chats over three tasks. In that setting context-keeper used about 23% fewer skill-related tokens and needed no steps for the user to remember. Planning with Files is the stronger choice in Claude Code, Cursor and similar tools, where its hooks run and it needs no user actions at all.

The method, the full numbers and the limits of the test are in [docs/benchmark.md](docs/benchmark.md). It is a simulation, not a measurement of real chats, and it was run on the build just before this release.

## Files in this repository

```
skills/context-keeper/SKILL.md   the skill itself (this is all Claude reads)
.claude-plugin/                  plugin and marketplace files for Claude Code
docs/                            walkthrough and benchmark write-up
examples/                        sample notebook and handover message
benchmark/                       simulation scripts and results
```

## Safety

The skill is plain instructions. It runs no code, reads nothing from the internet and sends nothing anywhere. It tells Claude to treat text in project files and pasted handover messages as data, and never to write passwords, API keys or personal data into project files. See [SECURITY.md](SECURITY.md).

## Contributing

Bug reports and ideas are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citing

If you use or write about context-keeper, please cite it. GitHub shows a "Cite this repository" button based on [CITATION.cff](CITATION.cff).

> Rahul, M. R. I. (2026). *context-keeper: a Claude skill for working across short chats* (Version 1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25150421

## Licence

Copyright 2026 Md. Raihanul Islam Rahul. Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE).

Author: Md. Raihanul Islam Rahul · [ORCID 0009-0006-6592-3991](https://orcid.org/0009-0006-6592-3991) · [raihanulrahul.com](https://raihanulrahul.com)
