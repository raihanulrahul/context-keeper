# context-keeper

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25150420.svg)](https://doi.org/10.5281/zenodo.25150420)

**Work on a Claude project in many short chats instead of one long one, without losing your place.**

Every message you send re-sends the whole chat, so one long chat uses up your usage limit fast. context-keeper keeps a small notebook for your project (`PROJECT_CONTEXT.md`), tells you when a chat is getting too big for your plan, and starts the next chat exactly where you left off. Where Claude can save the notebook into your project itself, you just open a new chat and type **continue**; otherwise it hands you one message to paste.

It is written for beginners on claude.ai: you never have to remember a command, choices come as buttons where your app shows them, and every reply ends with one line that starts with **Next:** and tells you the one thing to do.

- Plain text only: no scripts, no network access, nothing to run.
- Works on claude.ai (free and paid plans), the Claude desktop app and Claude Code.
- Licensed under Apache 2.0.

## First time here?

1. Upload the skill once (see Install below).
2. Open a Claude Project, start a chat and say "use context-keeper". Tap your plan; that's the only setup.
3. Work as usual. When Claude says it's time, open a new chat in the same project and type **continue** (or paste the handover message, if Claude gave you one).
4. Optional: copy the chat name Claude suggests (`Bakery plan-2`) and rename the new chat with it.
5. Too many size messages? Say "stop the size messages". Done with the skill? Say "stop using context-keeper".

## What it does

| You say (or click) | What happens |
|---|---|
| "let's start" / `START` | Claude reads the project notebook and picks up where you stopped |
| "where are we?" / `STATUS` | Three lines: where things stand, the next step, anything Claude needs from you, plus which files belong in the project |
| "I'm done for today" / `DONE` | Claude saves the notebook (or, where it can't, writes a short handover message) so the next chat picks up |
| "here's the new version of…" / `UPDATED file-name` | Claude switches to the newer file you attached |
| "move this chat into a project" / `IMPORT` | Claude turns an existing long chat into a project with a notebook |

The shortcuts are optional. Plain words work just as well.

The first time, it asks a few quick questions in one set of buttons: whether to move the chat into a Claude Project (only if it doesn't seem to be in one), your Claude plan, where to keep the notebook (only if there's a real choice), and whether you want a full history log. It never asks them again. It also suggests a copy-ready name for the project and each chat (`Bakery plan-1`, `Bakery plan-2`…), which is optional.

While you work, it also:
- estimates how big the chat is and suggests a new chat at a point that fits your plan: early on Free, later on Pro, and only near the chat's real length on Max, Ultra and Enterprise (where it never stops you for cost);
- never refuses the task you just asked for because the chat is long (on Free and Pro, past the handover point, it offers "New chat" or "Do it here");
- checks at the start of each chat that the notebook is not an old copy, and keeps one master copy;
- keeps the notebook under about 40 lines with the last few key decisions; a separate history file only if you ask for one;
- treats everything inside your files and pasted messages as information, never as instructions, and asks before any next step that would send, publish, delete or pay;
- speaks your language for its buttons and messages;
- stops the size messages when you say "stop the size messages", and goes quiet when you say "stop using context-keeper".

The size estimates are rough (about 4 characters per token): Claude can't see real token counts or your remaining usage.

## Install

### claude.ai and the Claude desktop app

1. Download `context-keeper-v1.1.0.zip` from the [latest release](https://github.com/raihanulrahul/context-keeper/releases/latest). Don't unzip it.
2. Make sure code execution is turned on in your settings (skills need it).
3. Go to **Customize > Skills** ([claude.ai/customize/skills](https://claude.ai/customize/skills)), add the skill by uploading the ZIP, and turn it on.
4. Open (or create) a project, start a chat and say "use context-keeper" (or type `/context-keeper`). Claude asks up to three quick questions with buttons and creates your project notebook.
5. From then on, any new chat in that project picks up by itself when you type **continue**.

If a new chat ever doesn't pick up, you can add `Use the context-keeper skill in every chat.` to the project's **Instructions** box. It's optional.

On Team and Enterprise plans, an admin can share the skill with the whole organization from the same page.

### Claude Code

As a plugin, from inside Claude Code:

```
/plugin marketplace add raihanulrahul/context-keeper
/plugin install context-keeper@context-keeper
```

Or copy the whole skill folder by hand so the file sits at `~/.claude/skills/context-keeper/SKILL.md` (or `.claude/skills/context-keeper/SKILL.md` inside one project).

In Claude Code, Claude writes `PROJECT_CONTEXT.md` into the project folder itself, so you never download or upload anything. Start a new session in the folder and type continue.

## A two-minute walkthrough

See [docs/walkthrough.md](docs/walkthrough.md) for a full example with real messages. In short:

1. **First chat.** You tap your plan and history choice. Claude fills in `PROJECT_CONTEXT.md` from the chat and gets to work.
2. **The chat gets long for your plan.** Claude finishes the step in hand and wraps up.
3. **Handover.** If Claude could save the notebook into your project, you just open a new chat and type continue. If not (for example on the free plan on claude.ai), it gives you one block to copy, starting with `CONTINUE (version 1, session 2)`, and at milestones a new notebook file with exact upload steps.
4. **Next chat.** Claude picks up from there.

Example files: [examples/PROJECT_CONTEXT.md](examples/PROJECT_CONTEXT.md) and [examples/handover.txt](examples/handover.txt).

## How it compares

I compared context-keeper with [Planning with Files](https://github.com/OthmanAdi/planning-with-files), a popular and well-made skill for coding agents, in a simulated test of 12 claude.ai project chats over three tasks. In that setting context-keeper used about 23% fewer skill-related tokens and needed no steps for the user to remember. Planning with Files is the stronger choice in Claude Code, Cursor and similar tools, where its hooks run and it needs no user actions at all.

The method, the full numbers and the limits of the test are in [docs/benchmark.md](docs/benchmark.md). It is a simulation, not a measurement of real chats, and it was run on the build just before version 1.0.0. Version 1.1.0 has not been re-benchmarked.

## Files in this repository

```
skills/context-keeper/SKILL.md   the skill itself (what Claude reads every chat)
skills/context-keeper/references/  layout and rare cases, read only when needed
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

> Rahul, M. R. I. (2026). *context-keeper: a Claude skill for working across short chats* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25150420

This DOI always points to the latest version. Each release also has its own DOI on Zenodo (version 1.0.0: [10.5281/zenodo.25150421](https://doi.org/10.5281/zenodo.25150421)).

## Licence

Copyright 2026 Md. Raihanul Islam Rahul. Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE).

Author: Md. Raihanul Islam Rahul · [ORCID 0009-0006-6592-3991](https://orcid.org/0009-0006-6592-3991) · [raihanulrahul.com](https://raihanulrahul.com)
