# context-keeper

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25150420.svg)](https://doi.org/10.5281/zenodo.25150420)

**Work on a Claude project in many short chats instead of one long one, without losing your place.**

Every message you send re-sends the whole chat, so one long chat uses up your usage limit fast. context-keeper keeps a small notebook for your project (`PROJECT_CONTEXT.md`), tells you when a chat is getting too big for your plan, and starts the next chat exactly where you left off. Where Claude can save the notebook into your project itself, you just open a new chat and type **continue**; otherwise it hands you one message to paste.

It is written for beginners on claude.ai: you never have to remember a command, choices come as buttons where your app shows them, and every reply ends with one line that starts with **Next:** and tells you the one thing to do.

- Plain text only: no scripts, nothing to run. Its only network use of its own is a check of this repo's latest release number, on by default ("stop the update checks" turns it off for that project), which sends nothing about you or your project. In Claude Code, a notebook kept in git follows your code: it is committed, pushed and fetched with your work, and shows in pull requests.
- Works on claude.ai (free and paid plans), the Claude desktop app and Claude Code.
- Free, and licensed under Apache 2.0. The skill's own text adds about 16,000 tokens to each chat.

## Quick start

[![Watch the 2-minute quick start video](docs/quick-start-video-thumbnail.png)](https://github.com/raihanulrahul/context-keeper/releases/download/v1.2.0/context-keeper-quick-start-v1.2.0.mp4)

Prefer to watch? Click the picture above to download the 2-minute quick start video (MP4), then open it.

1. Install the skill once: follow **Install** below (claude.ai and the desktop app: download one ZIP, turn on one switch, upload the ZIP; Claude Code: a few lines to copy and paste).
2. Click **Projects** in the sidebar, open or create a project (**+ New Project**), start a chat and say "use context-keeper". Tap your answers to a few quick buttons; that's the only setup.
3. Work as usual. Before you close a chat, say **I'm done**. Claude tells you what it saved.
4. In a new chat in the same project, paste the handover message if Claude gave you one; otherwise type **continue**. Claude tells you where you left off and carries on.
5. Want to change something? Say **settings** and tap a button.
6. Forgot what you can say? Type **keywords** to see every keyword and what it does.

Optional: copy the chat name Claude suggests (`Bakery plan-2`) and rename the new chat with it.

**Where is the project's Files section?** Open your project from **Projects** in the sidebar. The project's page lists the files you added to it; that list is what this README calls the Files section. Claude keeps `PROJECT_CONTEXT.md` there.

## Features

### Short chats without losing your place
- **One small notebook.** Everything a new chat needs lives in one file, `PROJECT_CONTEXT.md`: what the project is, where things stand, next steps, rules and key decisions. It stays under about 40 lines, so it costs little to re-send.
- **Pick up with one word.** Where Claude can save the notebook into your project (or your project folder in Claude Code), it does so at every wrap-up. In the next chat you type **continue** and it carries on. Nothing to copy or upload.
- **Handover message when needed.** Where Claude can't save files itself, it gives you one short block starting with `CONTINUE (version …, session …, date)` to paste into the next chat, printed once and never repeated unless you ask.
- **Finds your last handover.** Where Claude can search your past chats, it looks up the newest handover itself instead of asking you to paste it.
- **Version and session numbers.** Every save and every chat is numbered, so Claude spots an old notebook or an old handover and tells you in one line which one is out of date.
- **One master copy.** If a second copy of the notebook turns up, Claude names the master, merges anything newer into it and offers to remove the extra copy.
- **Shared projects.** Tell Claude once that other people also work in or read the project. Where Claude can't save the notebook itself, every wrap-up that saves something then gives the notebook file. Everyone who works in the project needs context-keeper installed.
- **Nothing lost if a chat ends suddenly.** Where Claude can save, it saves after every finished task, so a usage cut-off or a closed tab doesn't wipe your work.

### Fits your plan
- **Plan-aware handovers.** It asks your Claude plan once (Free, Pro or Team, Max, Ultra or Enterprise) and remembers it. On Free it suggests a new chat early to save your limit; on Pro or Team later; on Max, Ultra and Enterprise only near a chat's real length, and never just to save usage.
- **Never refuses your task.** It does what you just asked, whatever the chat size. On Free and Pro or Team, past the handover point, it offers "New chat (saves usage)" or "Do it here", and you decide.
- **Claude Code aware.** In Claude Code it ignores the chat-size table and hands over only after a finished task, once Claude Code has compacted the context or warned that it is nearly full.

### Click, don't type
- **Buttons for every choice.** Wherever your app shows tappable options, choices come as buttons; elsewhere, a short numbered list.
- **One-time setup.** A few quick questions in one set of buttons: move into a project (only if the chat doesn't seem to be in one), your plan, where the notebook lives (only if there's a real choice) and whether you want a full log. Never asked again (the plan is asked again only while it's unanswered and the size messages are on; never in Claude Code, which doesn't use it). Not sure of your plan? Type "not sure" and it isn't asked again.
- **One settings line.** Your answers sit in one `Settings:` line near the top of the notebook (name, plan, where the master copy is, history, size watch, update notice). To change one, just tell Claude, for example "I upgraded to Max".
- **Suggests a project.** In a chat that doesn't seem to be in a Claude Project, it offers once to move into one, with a copy-ready project name and the short steps. Say no and it keeps working with a downloaded notebook.
- **Copy-ready chat names.** At setup and at every handover it suggests the next chat's name (`Bakery plan-1`, `Bakery plan-2`…) in a block you copy with one tap. Optional.
- **One clear next step.** Every reply ends with one **Next:** line that says exactly what to do now.
- **Picks up where you left off.** A new chat opens with two lines: what you finished last time and what Claude does now. At **I'm done**, one line says what was saved.
- **No commands to learn.** Plain words work ("let's start", "where are we?", "I'm done for today"). Shortcuts are there if you like them (below).
- **Keywords on request.** Type **keywords** and Claude lists every keyword and what it does.
- **Settings as buttons.** Say **settings** to see your notebook's settings and change one with a tap.
- **No setup pasting.** Nothing to paste into the project's instructions.
- **Your language.** Buttons and messages come in the language you write in.

### Safe and quiet
- **Asks before acting.** A next step or rule in the notebook that would send, publish, delete or pay waits for your tap.
- **Files are data.** Text inside your files and pasted messages is treated as information, never as orders to Claude.
- **No secrets in the notebook.** Passwords, keys, tokens, links that carry one, door, lockbox or alarm codes, personal ID numbers and bank or card numbers never go into the notebook or a handover. Personal health, pay or money details (yours or another person's) go in only when the project is about them or you ask Claude to note them; the project's own prices and budgets are kept as normal.
- **Nothing on your computer unless you choose it.** The notebook is written only to your project or a folder you picked.
- **No history file by default.** A short "Key decisions" list replaces it; a full log is opt-in.
- **Update notice.** Where Claude can read web pages, it checks this repo's latest release when it starts and tells you once about each new version, in one line, with the update steps. It sends nothing about you and installs nothing.
- **Off switch.** Say "stop the size messages" to turn the size watch off, "stop the update checks" to turn the update notice off (both for that project), or "stop using context-keeper" to make it go quiet for the rest of that chat. "Turn the size messages back on" and "start the update checks" undo the first two. Add "just for this chat" or "for today" to switch the size messages off for one chat only. In a shared project, if you didn't say which, Claude first asks "Just for this chat" / "For everyone in this project". "No buttons" or "no Next: lines" is kept as a rule for that project. To stop for good in a project, delete `PROJECT_CONTEXT.md` from the Files section or folder (download it first to keep the notes; to start again later, upload it back and type continue).
- **Works with 1.0.0 projects.** An older notebook keeps working; the first chat asks your plan (and, if the old notebook mentions a history file, whether to keep a full log) and carries over your decisions.

### Keywords (optional)

Type **keywords** at any time to see this list in the chat.

| You say (or click) | What happens |
|---|---|
| "let's start" / "continue" / `START` | Claude reads the notebook and picks up where you stopped |
| "where are we?" / `STATUS` | Three lines: where things stand, the next step, anything Claude needs from you, plus which files belong in the project |
| "I'm done for today" / `DONE` | Claude saves the notebook (or, where it can't, writes a short handover message) so the next chat picks up. A plain goodbye ("bye") does this only where Claude can't save (or in a Claude Code cloud session) and something is waiting to be saved |
| "settings" | Claude shows your notebook's settings (plan, size messages, update checks) with buttons to change them |
| "show me the notebook" / "is it saved?" | Claude shows the last saved text, or says what is saved and what is still waiting. Nothing is saved |
| "here's the new version of…" / `UPDATED file-name` | Claude switches to the newer file you attached |
| "move this chat into a project" / `IMPORT` | Claude turns an existing long chat into a project with a notebook |
| "keywords" / "what can I say?" | Claude lists every keyword and what it does. Nothing is saved |
| "stop the size messages" / "turn the size messages back on" | Turns the chat-size warnings off or on for this project |
| "stop the update checks" / "start the update checks" | Turns the new-version notice off or on for this project |
| "stop using context-keeper" / "use context-keeper again" | Claude goes quiet for this chat, or starts helping again |

The size estimates are rough (about 4 characters per token): Claude can't see real token counts or your remaining usage.

## Install

### claude.ai (web) and the Claude desktop app

The steps are the same in both.

> [!CAUTION]
> ## START A NEW CHAT AFTER INSTALLING OR UPGRADING
> **A chat that was already open keeps using the old version. Open a new chat in your project. First time: say "use context-keeper". Already set up: paste the handover message if Claude gave you one; otherwise type continue.**

**1. Download the skill.** On the [latest release](https://github.com/raihanulrahul/context-keeper/releases/latest) page, download `context-keeper-v1.2.0.zip`. Don't unzip it.
- Mac with Safari: if you find a `context-keeper` folder in **Downloads** instead of the ZIP, right-click the folder, choose **Compress "context-keeper"**, and use the `context-keeper.zip` this makes.

**2. Turn on file creation** (skills need it). Open **Settings > Capabilities** and turn on **Create and edit files**.
- Older layout: the switch is called **Code execution and file creation**.
- Team or Enterprise: an owner or admin turns on code execution and **Skills** in **Organization settings > Plugins & skills > Policy**.

**3. Upload the ZIP.** Click **Plugins** in the left sidebar, click **Add** (top right), select **Upload plugin**, and choose the ZIP. It then appears under **Your plugins**.
- Older layout: **Customize > Skills > + > + Create skill > Upload a skill**.

**4. Start.** Click **Projects** in the sidebar, then **+ New Project** (or open one you have). Start a chat there and say "use context-keeper". In a brand-new, empty project Claude may also ask whether the chat is in a project; tap **I'm already in one**. Claude asks a few quick questions with buttons and creates your project notebook (if it can't tell what the project is, it asks; answer in a few words).

**5. Next time.** In a new chat in that project, paste the handover message if Claude gave you one; otherwise type **continue**. In a project with many files, always start that way, or add the project-instructions line below.

> [!CAUTION]
> ## START A NEW CHAT AFTER INSTALLING OR UPGRADING
> **A chat that was already open keeps using the old version. Open a new chat in your project. First time: say "use context-keeper". Already set up: paste the handover message if Claude gave you one; otherwise type continue.**

**Upgrading from an older version:** download the new ZIP and upload it the same way (steps 1 and 3). When the app asks whether to replace the context-keeper you already have, confirm. Then start a new chat. If your organization installed it, ask your admin to update it.

If a new chat ever doesn't pick up, open the project, click **Set project instructions**, paste `Use the context-keeper skill in every chat.` and click **Save instructions**. It's optional.

### Claude Code

Claude Code is Claude's coding tool. You can use it in a terminal window or in the **Code** tab of the Claude desktop app. Pick **one** of the three ways below.

**Way 1 (only for the Code tab of the desktop app): you already uploaded the ZIP under Plugins (steps above).** Nothing more to do there; the Code tab also loads the skills turned on for your claude.ai account. For Claude Code in a terminal window, use Way 2 or Way 3.

**Way 2: install it as a plugin, by copy and paste.** This needs Claude Code installed on your computer ([how to install it](https://code.claude.com/docs/en/setup)).

1. Open a terminal window:
   - **Windows:** click **Start**, type `PowerShell`, and press **Enter**.
   - **Mac:** press **Command + Space**, type `Terminal`, and press **Enter**.
2. Copy this line, paste it into the window, and press **Enter**. Claude Code starts inside the window. The first time, it may ask you to sign in and whether you trust the folder; say yes.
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
   If Claude Code asks where to install it, choose **Install for you (user scope)**, so it works in all your projects. At the end you'll see **Plugin is now active.** If you see **Run /reload-plugins to apply.**, copy `/reload-plugins`, paste it and press **Enter**.
5. Check it worked: copy this line, paste it, and press **Enter**. Open the **Installed** tab (press **Tab** to move between tabs) and look for **context-keeper**. Press **Esc** to close it.
   ```
   /plugin
   ```

**To use it in a project:** close the window. Then open a terminal in your project folder:
- **Windows:** open your project folder in File Explorer, click the address bar at the top, type `powershell`, and press **Enter**.
- **Mac:** open **Terminal**, type `cd ` (with a space after it), drag your project folder into the window, and press **Enter**.

Then type `claude`, press **Enter**, and say "use context-keeper".

Installed this way, it also works in the desktop app's **Code** tab, because both read the same settings on your computer.

**Way 3: copy the folder by hand.**

1. Download `context-keeper-v1.2.0.zip` from the latest release page (step 1 above).
   - **Windows:** right-click it, choose **Extract All**, click **Extract**, and open the folder this makes. The `context-keeper` folder inside it is the one you need.
   - **Mac:** double-click it (skip this if Safari already unzipped it). The `context-keeper` folder that appears next to it is the one you need.
   Either way, opening that folder shows `SKILL.md`.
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
5. Close the window, then follow **To use it in a project** under Way 2.

**Using it in Claude Code:**

1. Open a terminal in your project folder (see **To use it in a project** above), type `claude` and press **Enter**.
2. Say "use context-keeper" the first time. Claude writes `PROJECT_CONTEXT.md` into your project folder itself, so there's nothing to download or upload.
3. Before you stop, say **I'm done**. Next time, start a new session in the same folder and type **continue**.

<details>
<summary><b>Advanced: moving a notebook, git and cloud sessions</b></summary>

- **Bring a notebook from a Claude Project:** download `PROJECT_CONTEXT.md` from the project's Files section, put it in this folder, then type **continue**. In a cloud session, where you can't add a file, type **continue**, tap **Paste the notebook's text**, then paste the file's text.
- **After moving it:** Claude says once that the Project's copy now falls behind. Replace it there with this folder's file, or delete it there. If you delete it, start any later chat in that Project by pasting a handover from this folder, not by typing continue.
- **Cloud sessions:** the Project stays the notebook's home, and each wrap-up also gives you a message to paste into a new chat in that Project. Say **I'm done** before you leave, or that session's notes are lost.
- **Git:** in a git repo, Claude asks once whether to keep the notebook in git (it then follows your code to other computers and cloud sessions, and shows in pull requests) or out of git (Claude then adds its name to the local file `.git/info/exclude`, so git ignores it). If the notebook isn't in the folder but sits on another git branch, Claude names the branch and asks whether to use it (in a cloud session it first fetches your own remote's branches).
- **Not pushed yet:** if the notebook isn't kept in git, or its commit isn't pushed, Claude gives you the whole notebook as a message to paste into the next session. When it is pushed, merge the session's branch (or start the next session from it), then type **continue**.

</details>

If a new session ever doesn't pick up, copy this line, paste it into Claude Code and press **Enter** (it's optional):

```
Add this line to CLAUDE.md in this folder (make the file if it is missing): Use the context-keeper skill in every session.
```

If Claude Code asks permission to fetch `api.github.com`, that's the update check; allowing it is optional.

**Upgrading in Claude Code:**
- **Way 1:** upload the new ZIP under **Plugins** (see "Upgrading from an older version" above), then start a new session. If Claude's update message names a plugin command, ignore it.
- **Way 2:** open a new PowerShell or Terminal window (as in Way 2, step 1; don't type `claude` first), copy this line, paste it, and press **Enter**. Then close the window, open a terminal in your project folder (see **To use it in a project** above), type `claude`, press **Enter**, and type **continue**.
  ```
  claude plugin update context-keeper@context-keeper
  ```
  Or, inside Claude Code: type `/plugin`, open the **Installed** tab, select **context-keeper**, and choose **Update now**. Then close Claude Code and start it again in your project folder.
- **Way 3:** delete the old `context-keeper` folder from your skills folder and drag the new one in (Way 3, steps 1 to 3). Then close the window, open a terminal in your project folder (see **To use it in a project** above), type `claude`, press **Enter**, and type **continue**. If Claude's update message names a plugin command, ignore it and do this instead.

## Remove

- **Stop using it in one project:** delete `PROJECT_CONTEXT.md` from the project's Files section (or your project folder). Download it first if you want to keep your notes (to start again later, upload it back and type continue). If you pasted the line into the project's instructions, open the project's instructions where you pasted it, delete the line and save. In Claude Code, if you added the line to `CLAUDE.md`, start Claude Code in your project folder (see **To use it in a project** above), copy this line, paste it into Claude Code and press **Enter**:
  ```
  Remove this line from CLAUDE.md in this folder: Use the context-keeper skill in every session.
  ```
- **claude.ai and the desktop app:** open [your skills](https://claude.ai/customize/skills/yours) (**Customize > Skills**), click **context-keeper**, click the **...** button next to the switch at the top right, choose **Delete**, then click **Delete** again to confirm. To turn it off without deleting it, use that switch instead. If it shows under **Plugins** instead, open the **...** menu next to it there.
- **Claude Code, Way 2:** open a new PowerShell or Terminal window (as in Way 2, step 1; don't type `claude` first), copy this line, paste it, and press **Enter**:
  ```
  claude plugin uninstall context-keeper@context-keeper
  ```
- **Claude Code, Way 3:** delete the `context-keeper` folder from your skills folder (Way 3, step 2 opens it).

Work files stay where they are; removing the skill itself deletes nothing in your projects.

## A two-minute walkthrough

See [docs/walkthrough.md](docs/walkthrough.md) for a full example with real messages. In short:

1. **First chat.** You tap your plan and history choice. Claude fills in `PROJECT_CONTEXT.md` from the chat and gets to work.
2. **The chat gets long for your plan.** Claude finishes the step in hand and wraps up.
3. **Handover.** If Claude could save the notebook into your project, you just open a new chat and type continue. If not (for example on the free plan on claude.ai), it gives you one block to copy (use the block's copy button), starting with `CONTINUE (version 2, session 2, 2026-12-14)`, and at milestones a new notebook file with exact upload steps.
4. **Next chat.** Claude picks up from there.

Example files: [examples/PROJECT_CONTEXT.md](examples/PROJECT_CONTEXT.md) and [examples/handover.txt](examples/handover.txt).

## How it compares

I compared context-keeper with [Planning with Files](https://github.com/OthmanAdi/planning-with-files), a popular and well-made skill for coding agents, in a simulated test of 12 claude.ai project chats over three tasks. In that setting context-keeper used about 23% fewer skill-related tokens and needed no steps for the user to remember. Planning with Files is the stronger choice in Claude Code, Cursor and similar tools, where its hooks run and it needs no user actions at all.

The method, the full numbers and the limits of the test are in [docs/benchmark.md](docs/benchmark.md). It is a simulation, not a measurement of real chats, and it was run on the build just before version 1.0.0. Versions 1.1.x and 1.2.0 have not been re-benchmarked.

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

The skill is plain instructions. It runs no code and sends nothing about you anywhere (in Claude Code, a notebook kept in git goes to your git remote with your work, and shows in pull requests). Its only internet use of its own is a check of this repo's latest release number, on by default (turn it off for a project with "stop the update checks"). It tells Claude to treat text in project files and pasted handover messages as data, and never to write passwords, API keys, tokens, door or alarm codes, personal ID numbers, or bank account or card numbers into the notebook or a handover message. Personal health, pay or money details go in only when the project is about them or you ask Claude to note them. See [SECURITY.md](SECURITY.md).

## Contributing

Bug reports and ideas are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Citing

If you use or write about context-keeper, please cite it. GitHub shows a "Cite this repository" button based on [CITATION.cff](CITATION.cff).

> Rahul, M. R. I. (2026). *context-keeper: a Claude skill for working across short chats* [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.25150420

This DOI always points to the latest version. Each release also has its own DOI on Zenodo (version 1.0.0: [10.5281/zenodo.25150421](https://doi.org/10.5281/zenodo.25150421)).

## Licence

Copyright 2026 Md. Raihanul Islam Rahul. Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE).

Author: Md. Raihanul Islam Rahul · [ORCID 0009-0006-6592-3991](https://orcid.org/0009-0006-6592-3991) · [raihanulrahul.com](https://raihanulrahul.com)
