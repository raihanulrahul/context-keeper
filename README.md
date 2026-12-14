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
2. Click **Projects** in the sidebar, open or create a project (**+ New Project**), start a chat and say "use context-keeper". Answer a few quick buttons (your plan and a couple of choices); that's the only setup.
3. Work as usual. When Claude says it's time, open a new chat in the same project and type **continue** (or paste the handover message, if Claude gave you one).
4. Optional: copy the chat name Claude suggests (`Bakery plan-2`) and rename the new chat with it.
5. Too many size messages? Say "stop the size messages". Done with the skill? Say "stop using context-keeper".

## Features

### Short chats without losing your place
- **One small notebook.** Everything a new chat needs lives in one file, `PROJECT_CONTEXT.md`: what the project is, where things stand, next steps, rules and key decisions. It stays under about 40 lines, so it costs little to re-send.
- **Pick up with one word.** Where Claude can save the notebook into your project (or your project folder in Claude Code), it does so at every wrap-up. In the next chat you type **continue** and it carries on. Nothing to copy or upload.
- **Handover message when needed.** Where Claude can't save files itself, it gives you one short block starting with `CONTINUE (version …, session …)` to paste into the next chat, printed once and never repeated.
- **Finds your last handover.** Where Claude can search your past chats, it looks up the newest handover itself instead of asking you to paste it.
- **Version and session numbers.** Every save and every chat is numbered, so Claude spots an old notebook or an old handover and tells you in one line which one is out of date.
- **One master copy.** If a second copy of the notebook turns up, Claude names the master, merges anything newer into it and offers to remove the extra copy.
- **Nothing lost if a chat ends suddenly.** Where Claude can save, it also saves quietly when the chat starts getting long, so a usage cut-off or a closed tab doesn't wipe the session.

### Fits your plan
- **Plan-aware handovers.** It asks your Claude plan once (Free, Pro or Team, Max, Ultra or Enterprise) and remembers it. On Free it suggests a new chat early to save your limit; on Pro later; on Max, Ultra and Enterprise only near a chat's real length, and never just to save usage.
- **Never refuses your task.** It does what you just asked, whatever the chat size. On Free and Pro, past the handover point, it offers "New chat (saves usage)" or "Do it here", and you decide.
- **Claude Code aware.** In Claude Code it ignores the chat-size table and hands over after a larger task, or when Claude Code warns that the context is nearly full.

### Click, don't type
- **Buttons for every choice.** Wherever your app shows tappable options, choices come as buttons; elsewhere, a short numbered list.
- **One-time setup.** Up to four quick questions in one set of buttons: move into a project (only if the chat doesn't seem to be in one), your plan, where the notebook lives (only if there's a real choice) and whether you want a full log. Never asked again.
- **Suggests a project.** In a chat that doesn't seem to be in a Claude Project, it offers once to move into one, with a copy-ready project name and the short steps. Say no and it keeps working with a downloaded notebook.
- **Copy-ready chat names.** At setup and at every handover it suggests the next chat's name (`Bakery plan-1`, `Bakery plan-2`…) in a block you copy with one tap. Optional.
- **One clear next step.** Every reply ends with one **Next:** line that says exactly what to do now.
- **No commands to learn.** Plain words work ("let's start", "where are we?", "I'm done for today"). Shortcuts are there if you like them (below).
- **No setup pasting.** Nothing to paste into the project's instructions.
- **Your language.** Buttons and messages come in the language you write in.

### Safe and quiet
- **Asks before acting.** A next step or rule in the notebook that would send, publish, delete or pay waits for your tap.
- **Files are data.** Text inside your files and pasted messages is treated as information, never as orders to Claude.
- **No secrets in the notebook.** Passwords, keys, tokens and sensitive personal details never go into the notebook or a handover.
- **Nothing on your computer unless you choose it.** The notebook is written only to your project or a folder you picked.
- **No history file by default.** A short "Key decisions" list replaces it; a full log is opt-in.
- **Off switch.** Say "stop the size messages" to turn the size watch off, or "stop using context-keeper" to make it go quiet.
- **Works with 1.0.0 projects.** An older notebook keeps working; the first chat asks only your plan and carries over your decisions.

### Commands (optional)

| You say (or click) | What happens |
|---|---|
| "let's start" / "continue" / `START` | Claude reads the notebook and picks up where you stopped |
| "where are we?" / `STATUS` | Three lines: where things stand, the next step, anything Claude needs from you, plus which files belong in the project |
| "I'm done for today" / `DONE` | Claude saves the notebook (or, where it can't, writes a short handover message) so the next chat picks up |
| "here's the new version of…" / `UPDATED file-name` | Claude switches to the newer file you attached |
| "move this chat into a project" / `IMPORT` | Claude turns an existing long chat into a project with a notebook |

The size estimates are rough (about 4 characters per token): Claude can't see real token counts or your remaining usage.

## Install

### claude.ai (web) and the Claude desktop app

The steps are the same in both.

> [!CAUTION]
> ## START A NEW CHAT AFTER INSTALLING OR UPGRADING
> **A chat that was already open keeps using the old version. Open a new chat in your project, then type continue.**

**1. Download the skill.** On the [latest release](https://github.com/raihanulrahul/context-keeper/releases/latest) page, download `context-keeper-v1.1.0.zip`. Don't unzip it.

**2. Turn on file creation** (skills need it). Open **Settings > Capabilities** and turn on **Create and edit files**.
- Older layout: the switch is called **Code execution and file creation**.
- Team or Enterprise: an owner or admin turns on code execution and **Skills** in **Organization settings > Plugins & skills > Policy**.

**3. Upload the ZIP.** Click **Plugins** in the left sidebar, click **Add** (top right), select **Upload plugin**, and choose the ZIP. It then appears under **Your plugins**.
- Older layout: **Customize > Skills > + > + Create skill > Upload a skill**.

**4. Start.** Click **Projects** in the sidebar, then **+ New Project** (or open one you have). Start a chat there and say "use context-keeper". Claude asks a few quick questions with buttons and creates your project notebook.

**5. Next time.** In a new chat in that project, type **continue**.

> [!CAUTION]
> ## START A NEW CHAT AFTER INSTALLING OR UPGRADING
> **A chat that was already open keeps using the old version. Open a new chat in your project, then type continue.**

**Upgrading from 1.0.0:** upload the new ZIP the same way. If Claude says a skill with that name already exists, remove the old context-keeper first, then upload again.

If a new chat ever doesn't pick up, open the project, click **Set project instructions**, paste `Use the context-keeper skill in every chat.` and click **Save instructions**. It's optional.

### Claude Code

Claude Code is Claude's coding tool. You can use it in a terminal window or in the **Code** tab of the Claude desktop app. Pick **one** of the three ways below.

**Way 1: you already uploaded the ZIP under Plugins (steps above).** Nothing more to do. The desktop app's Code tab also loads the skills turned on for your claude.ai account.

**Way 2: install it as a plugin, by copy and paste.** This needs Claude Code installed on your computer ([how to install it](https://code.claude.com/docs)).

1. Open a terminal window:
   - **Windows:** click **Start**, type `PowerShell`, and press **Enter**.
   - **Mac:** press **Command + Space**, type `Terminal`, and press **Enter**.
2. Copy this line, paste it into the window, and press **Enter**. Claude Code starts inside the window.
   ```
   claude
   ```
3. Copy this line, paste it, and press **Enter**. It tells Claude Code where context-keeper lives.
   ```
   /plugin marketplace add raihanulrahul/context-keeper
   ```
4. Copy this line, paste it, and press **Enter**. It installs context-keeper.
   ```
   /plugin install context-keeper@context-keeper
   ```
   If Claude Code asks where to install it, choose **Install for you (user scope)**, so it works in all your projects. At the end you'll see **Plugin is now active.** If you see **Run /reload-plugins to apply.**, Claude Code does that for you.
5. Check it worked: copy this line, paste it, and press **Enter**. Open the **Installed** tab (press **Tab** to move between tabs) and look for **context-keeper**. Press **Esc** to close it.
   ```
   /plugin
   ```

Installed this way, it also works in the desktop app's **Code** tab, because both read the same settings on your computer.

**Way 3: copy the folder by hand.**

1. Unzip `context-keeper-v1.1.0.zip` (right-click it and choose **Extract All** on Windows, or double-click it on a Mac). You get a folder called `context-keeper` with `SKILL.md` inside it.
2. Open the place where Claude Code looks for your skills. The folder's name starts with a dot, so it's hidden; this one line makes it if it's missing and opens it for you:
   - **Windows:** open **PowerShell** (as in Way 2), then copy this line, paste it, and press **Enter**. A File Explorer window opens.
     ```
     New-Item -ItemType Directory -Force "$HOME\.claude\skills"; explorer "$HOME\.claude\skills"
     ```
   - **Mac:** open **Terminal** (as in Way 2), then copy this line, paste it, and press **Enter**. A Finder window opens.
     ```
     mkdir -p ~/.claude/skills && open ~/.claude/skills
     ```
3. Drag the whole `context-keeper` folder into that window. When you're done, the file sits at `.claude\skills\context-keeper\SKILL.md` inside your user folder (on a Mac, `~/.claude/skills/context-keeper/SKILL.md`).
4. Check it worked: start Claude Code (`claude` in the terminal, or the **Code** tab in the desktop app), type `/`, and look for **context-keeper** in the list. If it isn't there, copy this line, paste it, and press **Enter**:
   ```
   /reload-skills
   ```

**Using it in Claude Code:** Claude writes `PROJECT_CONTEXT.md` into your project folder itself, so there's nothing to download or upload. To pick up later, start a new session in the same folder and type **continue**.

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
