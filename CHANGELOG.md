# Changelog

All notable changes to context-keeper are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [1.2.0] - 2026-12-15

### Added
- A new chat opens with two short lines: what was finished last time, and what Claude does now.
- At "I'm done", one line says what was recorded: "Saved:" where Claude saved the notebook where the next chat reads it, "In the file:" for a file it gives you, "In the handover:" for a handover message.
- Say "settings" to see the notebook's settings, with buttons to turn the size messages or update checks off or on, or change your plan.
- Type "keywords" to see every keyword and what it does.
- README: a short quick start at the top, a Keywords section listing every keyword, and a 2-minute quick start video.

## [1.1.1] - not released on its own (included in 1.2.0)

### Added
- Update notice: where Claude can fetch web pages, it checks the latest release on GitHub when it starts and tells you once per new version, in one line with the update steps. It sends nothing about you or your project, installs nothing, and "stop the update checks" turns it off.
- If the notebook grows past about 60 lines, Claude offers to trim it.
- Handover messages now carry a `Project:` line; if it doesn't match the notebook's name, Claude asks which project the chat is for instead of merging.
- "Stop the update checks" / "start the update checks", "turn the size messages back on", and "use context-keeper again" to undo "stop using context-keeper".
- A damaged notebook (empty, cut off, no Version line) is never saved over; Claude offers to rebuild it or take a good copy. A deleted notebook can be recovered from the last chat.
- Any file whose first line is `# PROJECT_CONTEXT.md` is recognised as the notebook, even if renamed, and saved back under the exact name.
- On a phone or anywhere you can't download or upload, the handover message carries the whole notebook instead.
- Anything you ask Claude to remember about the project is saved right away where Claude can save.
- A "not sure" answer to the plan question sticks, so you aren't asked again every chat.
- Where Claude can't save the notebook itself, setup tells you to say "I'm done" before leaving a chat.

- The handover's first line now carries the date: `CONTINUE (version N, session N, YYYY-MM-DD)`.
- "The chat is too long" or "I keep hitting the limit" gets one line on why and buttons: save and start a new chat, set it up, or move the chat into a project.
- "Start over" asks first, with buttons "Start over (old notes are replaced)" / "Keep it".
- "next" and "go on" work like "continue".
- "show me the notebook" / "is it saved?" shows the last saved text and what is still waiting, without saving.
- "Just for this chat" or "for today" turns the size messages off for one chat only; "turn everything off" goes quiet and names the two switches.
- "Don't change the notebook" gets buttons "Stop updating it in this chat" / "Keep updating"; "no buttons" or "no Next: lines" is kept as a rule.
- To stop for good in a project: delete PROJECT_CONTEXT.md from the Files section or folder, downloading it first to keep the notes; to start again later, upload it back and type continue. Saying "use context-keeper again" with no notebook asks for the kept file before setting up a new one.
- A hand-over size you give ("hand over at about 50,000") is kept as a rule and replaces the plan's mark.
- Merging two projects' notebooks when you ask for it; a second, separate project gets its own notebook and steps.
- A link you listed in the Work files table may be opened when the task needs it.

### Fixed
- A notebook made or last saved by an older version (no `Settings:` line) now always gets the plan question as buttons in the first reply, even when the chat starts with a pasted handover message or only a task. Before, this step lived only in a side file and could be skipped.
- The `Settings:` line is now added at the next save and every saved copy has one. Before, such a notebook could be saved again without it.
- Every choice and yes/no question now uses the app's button tool, including questions about the user's own work. Claude loads the tool first when the app lists it only by name.
- Past the hand-over point, only the size-watch buttons show; never two sets for one question, and none before the first finished task. "New chat" and "Do it here" now both lead to a clear next step.
- The Next: line comes just before the buttons, so the buttons stay the last thing in the reply.
- The session number stays the same for the whole chat, even after a mid-chat save; only a newer handover pasted later moves it up.
- Work in units: where Claude can save, it saves the notebook after each finished task, and it hands over only right after a finished task, and only when the chat is past the size mark for the plan. It doesn't stop mid-task unless one task runs very long (then it stops at a natural checkpoint), so a long first reply can hand over safely without looping.
- "continue" does the first next step as one task, then stops and says what comes next.
- If the plan isn't answered, the notebook says "Plan not known" and the next chat asks again, instead of quietly assuming Pro or Team.
- Setup saves the notebook once, as Version 1, Session 1; saves during a chat keep that chat's session number, marked "(open)" until the chat hands over.
- The notebook is always the PROJECT_CONTEXT.md file, never a memory note.
- The skill's description now starts with when to load it and "never guess the plan", so short skill lists still show it.
- Shared projects: once you say other people also work in the project, every wrap-up that saves something gives the file, so nobody works from an old copy.
- A notebook kept in a Claude Code folder and opened on claude.ai: Claude asks once whether you still use that folder ("I still use that folder" / "I work here now"); if you do, it gives a handover message to paste into that folder and never an older file to save over the folder's newer one.
- Renaming the project: the handover message carries the old name too, so the next chat doesn't mistake it for a different project.
- Things you ask Claude to remember, forget or drop are kept even if you wrap up without other work.
- Two projects' notebooks in one place: Claude never saves one over the other.
- Pasting several large documents in one chat (chapters, tables) no longer keeps pushing the hand-over point away; the marks move once per chat at most, and never after the heads-up.
- The full log (PROJECT_HISTORY.md) is now given as a whole file the first time, so it can actually start on Free and Pro or Team.
- An older handover pasted by mistake: Claude asks before adding back rules or decisions the notebook no longer has.
- A PROJECT_CONTEXT.md you wrote by hand before installing is no longer called damaged: Claude offers to use it as the notebook (keeping every note) or leave it alone.
- Personal projects (fitness, budgeting): your own health or money details are kept when the project is about them or you ask; the project's prices and budgets are kept as normal; passwords, keys, personal ID numbers and bank or card numbers still never are.
- "Move it to a project" now says to move this chat rather than start a new one, so the work so far comes along.
- After you choose "Do it here", a long task is no longer cut short at the 1.5x checkpoint.
- Phone-only users: say once that you can't upload files, and every wrap-up gives the full notebook as a message to paste.
- Asking Claude to restyle the notebook keeps the lines and headings the next chat relies on.
- Typing "continue" later in a chat does one task, not every next step at once; when the skill loads mid-chat, it runs the start checks first.
- "Move this chat into a project" works from a plain chat with no notebook yet, and loads the skill by itself.
- A chat started by pasting a handover now reminds you once to say "I'm done" before leaving, so its work isn't lost.
- Work from a chat you closed without "I'm done" is picked up from past chats where Claude can search them; Claude says what it added and asks for any work file that changed there.
- Before suggesting you remove a file from the Files section, Claude checks it isn't the only copy and tells you to download it first if it might be.
- Trimming a long notebook never cuts a list you asked Claude to keep (a glossary, dates); it offers to move it to its own file instead.
- A handover message saved as a file in the Files section, or attached, is read like a pasted one; Claude says to remove or replace it only once a newer one is given.
- Before changing a work file it didn't make in this chat, Claude says which copy it's using, so edits you made elsewhere aren't overwritten.
- Reordering or changing the next steps is saved like any other note.
- A question about a setup choice ("what's the difference?") gets an answer and the buttons again, instead of being taken as a skip.
- Work written only in the chat (a draft, a plan, results) is given as a file at the wrap-up when the next chat needs it.
- Several tasks asked in one message are all finished before an automatic wrap-up.
- Saying "save" mid-chat gives you a file to upload where Claude can't save it itself (or the full notebook as a message if you can't upload), and Claude never says "saved" unless it is.
- Shared projects where Claude can't save: the upload step warns not to replace a newer copy someone else uploaded.
- A new project with no files yet no longer tells you that you're outside your project without a way to carry on.
- Claude Code in a git repo: Claude asks once whether to keep the notebook in git (it then follows your code: Claude commits it with your work and at wrap-up, and pushes it when your work is pushed) or out of git (it is then added to the local file `.git/info/exclude`); in a cloud session, whenever the notebook's commit isn't pushed, Claude gives the whole notebook as a message to paste into the next session.
- A handover pasted where Claude can't see the notebook never produces a file that would replace the real one.
- The "can't find the notebook" question never shows more than four buttons, the most the button tool allows.
- If the last chat may have ended without a handover, a first message with no task ("continue", a greeting or the skill's name) first asks whether you have changes to paste, instead of redoing work; "I'll paste what changed" says how. A notebook last saved over about three months ago asks "Carry on" / "Things changed".
- Claude Code cloud sessions with the notebook in git: Claude checks your other branches for a newer notebook before starting.
- Upload steps now say how: download the file, open the project's page, and add it under Files with +.
- Asking for a shorter handover tightens the wording but never drops a rule, decision or next step.
- The start-of-chat check that finds the newest notebook copy (file, pasted or saved handover, past chats) is now one rule, and saving follows one rule: anything that changes what the notebook records is saved in that reply, or carried in the next handover.
- Two handover messages pasted in one chat: Claude uses the newer one and adds anything finished that only the other shows.
- A lone "done" or "ok" right after an upload step means you did the step; it no longer ends the chat.
- A view-only team member, who can't change the project's files, gets the notebook as a downloaded master copy to attach to each new chat.
- The size estimate now counts tool results and screenshots.
- Claude Code in a git repo: Claude never stashes or reverts the notebook unless you ask, and commits it only if you chose "Keep it in git", already track it (then only along with your own commits), or ask. It restores its newer text if a checkout rolls it back.
- On Free, the size marks count from the chat's starting size, so the skill's own text (about 16,000 tokens) never uses them up.
- A handover message that is cut off is caught: Claude asks for the whole message before using it.
- A notebook is never built from a handover that lists only changes, unless you say the file can't be got back.
- Claude Code: a notebook in a parent folder up to the repo root, or in a worktree's main checkout, is found and used as the master.
- The outside-your-project message has a third button, "No notebook, just help me".
- Claude Code cloud sessions: the missing-notebook question offers "Paste the notebook's text".
- The "Name the new chat:" line comes before the handover block, and the next step says "paste the CONTINUE message above".
- The first handover in a chat says how: the block's copy button, and a new chat from the project's page.
- Upload steps: "if your download says PROJECT_CONTEXT (1), delete only the (1)".
- A goodbye ("that's all", "bye") wraps up only where Claude can't save the notebook itself (or in a Claude Code cloud session) and something is waiting to be saved.
- A save that fails or is blocked in a folder (read-only, plan mode): Claude says why once, holds saves, and gives the full notebook as a message at wrap-up if it still can't write.
- A second "I'm done" with nothing new saves nothing and says the notebook is already current.
- After a wrap-up where Claude can't save, more work gets one "the handover above is out of date, say I'm done again" line instead of a new handover after every task.
- Shared projects also cover people who only read the project, and Claude says once: "Everyone who works in this project needs context-keeper installed."
- Where a memory note disagrees with the notebook, the notebook wins, and Claude says so once.
- A repeating next step stays, marked "(repeats)"; past about 10 next steps Claude offers to move the rest to a work file; lists you asked to keep don't count toward the 60 lines.
- If a rule bars a name (a client's, say) that the project's name holds, Claude changes the name to a neutral one before the handover.
- Say you'll come back to the same chat, and the next step says so.
- Say the next chat can't read the folder (your phone, say), and the wrap-up also gives the full notebook as a message.
- "Keep it out of git": a blanket "commit everything" or "clean up untracked files" leaves the notebook out, and Claude says so.
- Cloud sessions say once: "Before you leave, say I'm done, or this session's notes are lost."
- Cloud sessions: a notebook you already track with no git answer noted is committed and pushed at wrap-up only if your work is pushed.
- Cloud sessions: a pasted handover is never written over a folder copy with a higher Version.
- Cloud sessions: the answer about another branch's newer notebook is noted, so it isn't asked again for that Version.
- The which-copy line is also given before Claude calculates or reports from a work file it didn't make in this chat.
- Two different work files sharing a name: Claude lists both and asks which is which. A listed work file that is gone is never rebuilt unasked; a renamed one is updated in the table.
- After /rewind, /resume, a compaction, or a git checkout, reset, stash, pull, rebase or merge, Claude re-reads the notebook; git conflict markers in it are treated as two copies and both sides are kept.
- Claude never commits the notebook on a detached HEAD, says so when a push is rejected, and never force-pushes unasked.
- Runs with no one to answer (claude -p, a scheduled run) take the default or the choice that changes nothing, say so, and ask next session.
- A changed git answer rewrites the note and the `.git/info/exclude` line.
- Door, lockbox and alarm codes and links that carry a key are never written. Another person's health, pay or money details go in only when the project is about them or you ask; they are left out of a notebook summary written for someone else, and Claude says which the notebook holds before it goes public.
- "For all my projects": Claude says the rule is kept for this project only.
- The plan question is asked again only while the size messages are on, and never in Claude Code.
- Saying "skip" at setup, or naming a plan with no button (Education, a work plan), is saved as "Plan not sure" and never asked again; the question ends "Not sure? Type not sure."
- The update notice ends "if your organization installed it, ask your admin instead".
- The skill also loads when a chat's first message is only a file or an image.
- The setup message now reads "Already in one? Tap I'm already in one."
- With no button tool and several questions, the list is lettered (A, B, C) with numbered options, and you reply like "A2 B1".
- No question shows more than four buttons; with more options, the rest can be typed.
- No clear pick at "New chat" / "Do it here" counts as "Do it here".
- A task plainly for a different project asks "It belongs here" / "Wrong project" before it is saved in this notebook.
- After a plan change, Claude says once that the size marks moved.
- A typed number or a button's words picks that button; a thumbs-up is a yes only to a yes/no question, never to a risky step; a late tap on a changed question is asked again; in voice, the list is read out.
- The big-paste guard also covers long prose (a transcript, a contract): a short outline and the parts the task needs.
- If two copies of the skill are loaded, the higher version is followed.
- A setup file attached to the chat instead of the Files section: Claude says once that an attachment reaches only this chat, and repeats the Files step.
- "In this Claude Project" is offered as the notebook's place only when the chat shows a project.
- Full log turned off: if PROJECT_HISTORY.md is in the Files section, Claude says to download it first before removing it.
- On Free, about 6,000 tokens past the hand-over point, the "New chat" / "Do it here" question adds one line that the chat may soon hit the limit.
- A wrap-up that gives only a handover message says to paste it, and that typing only continue would miss that chat's changes.
- Asking only what the skill is gets a two or three line answer and buttons "Set it up" / "Not now".
- A first message that is only the suggested chat name counts as "continue", and Claude says it was the chat's name. Where Claude can't save the notebook itself and no handover message was pasted, it does no step yet and asks with buttons "I'll paste the CONTINUE message" / "There is none, carry on".
- Claude Code in a git repo: a notebook that sits only on another branch is found, also when you ask to set up context-keeper or start with a task; Claude names the branch (the copy with the highest Version) and asks "Use that branch's notebook" / "Set up a new one here", and says once that the branch's work isn't in your folder until that branch is merged. Outside a git repo, parent folders are searched only below your home folder, and Claude asks "Use it" / "Not this project" once before using a copy found there.
- No project (a downloaded notebook): a changed work file's next step says to keep it and attach it to the new chat, not to upload it to a Files section.
- Setup in an empty chat with nothing to name the project from asks what the project is before saving.
- "continue" after a wrap-up where you said you'd come back to the same chat just does the next step.
- With a "no Next: lines" rule, a step you must do by hand is still said, as a plain sentence.
- An update check that is denied with no one there to answer is treated as a failed check; the setting stays as it is.
- Shared projects: when the notebook may be behind, Claude says the last chat may be a teammate's and to ask whoever worked last for their handover.
- After "stop using context-keeper", it comes back with "use context-keeper again", "I'm done", "where are we?", UPDATED or IMPORT; a plain "continue" mid-chat doesn't bring it back. After the buttons "No notebook, just help me" or "Stop updating it in this chat", only "use context-keeper again" (or a notebook that appears) brings it back; after "Stop updating it in this chat", "I'm done" saves nothing and asks "Update it now" / "Leave it".
- The "say I'm done before you leave" reminder is also given while saves are held (no notebook file yet, a read-only folder).
- On Free, the size marks count from the chat's size when the skill loaded, also when it loads mid-chat (if the chat is then already past the plan's hand-over point, the plan's own marks are kept); a long single task is checked at that starting size plus one and a half times the plan's mark. A hand-over size you give is counted as you say it and never moved.
- A notebook from an older version that mentions a history file: the first chat also asks whether to keep a full log.
- Every handover given on a mid-chat "save" carries the next session number.
- A whole-notebook handover from a computer folder or a cloud session, pasted into a chat with no project: Claude no longer asks for the file or names a Files section; the wrap-up gives the whole notebook as a message to paste into a new session in that folder.
- A hand-written PROJECT_CONTEXT.md you chose to leave alone: Claude says once that renaming it stops the question.
- A plain "save" that gives a handover message ends with "Keep the message above in case this chat ends, and carry on here."
- Cloud sessions: work done after a wrap-up gets one reminder to say "I'm done" again before leaving.
- When you can't upload, the wrap-up and "where are we?" no longer name an upload step for changed work files.
- Shared projects: a handover pasted over a teammate's notebook keeps both people's notes; if you can't upload, Claude says once that teammates won't see the notes until the file is uploaded.
- Long rules in the skill (buttons, the missing-notebook steps, damaged or hand-written files, the handover message) are split into short points.
- A notebook moved from a Claude Project into a computer folder (for example when you start using Claude Code): Claude says once that the Project's copy now falls behind, and to replace it with the folder's file or delete it there. In a shared project, every wrap-up that saves something repeats that step. If the Project's copy shows a higher Version or a teammate's notes, Claude first asks you to paste its text, so nothing is overwritten.
- A notebook kept in a folder and carried through chats elsewhere (a phone, say): each of those chats hands over the whole notebook, so the next chat or session never gets a changes-only message with no notebook behind it.
- A pasted whole-notebook handover is no longer followed by a request for the file or by the "doesn't seem to be inside your project" line, and it counts as the folder's newest copy.
- The "Name the new chat" line is left out when the next stop is a session in a folder.
- Shared projects: "can't upload files" is noted with who said it and holds only for them; "stop the size messages" first asks "Just for this chat" / "For everyone in this project".
- A work file that is gone: Claude points to where its master copy lives, or to the chat that gave it. Where Claude reads the master copy itself, it no longer says a newer one should be attached.
- Git branches: the branch lookup also runs when a chat starts with a pasted handover (there the second button reads "Carry on from this message"); with equal Versions on two branches Claude takes the higher Session, then the later date, and names both; in a shared repo the cloud-session branch question is asked once per branch.
- The off switch rule is split into short points.
- Shared projects, notebook moved to one person's computer folder: teammates' chats in the Project are no longer asked about a folder they don't have; they work from the Project's copy and get the file at wrap-up.
- A notebook kept in a computer folder and opened in the Project with only "continue": Claude asks "I still use that folder" / "I work here now" before doing any step. The file it gives for that folder says not to save it over a copy there with a higher Version, and a pasted whole-notebook handover is no longer followed by a request for the file.
- Cloud sessions: a pasted notebook keeps its master copy's place, and Claude says once that the copy there is behind until the session's handover is pasted there.
- Shared projects: the update line adds "Tell your teammates too."; a size-message question is skipped when you already said "just for this chat"; a project renamed by a teammate gets a "Same project, renamed" button; where a note holds for one person only, Claude asks who is typing if it can't tell.
- After "turn everything off", saying the chat is too long turns context-keeper back on.
- If you can't download or upload and keep the notebook as a downloaded file, the wrap-up no longer says "in this project".
- README: how to bring a notebook from a Claude Project into Claude Code, also in a cloud session (type continue and tap "Paste the notebook's text").
- Where Claude can't save the notebook itself, a handover lists every change since the newest notebook copy the chat actually read, so a file an earlier chat gave but nobody uploaded no longer hides that chat's changes.
- A notebook moved from a Claude Project into a computer folder: if you delete the Project's copy, Claude says to start later chats in that Project by pasting a handover from the folder, not by typing continue. Moved back with "I work here now": Claude says once that the folder's copy now falls behind (if it shows a higher Version, paste its text first; then delete it there, or save each new file over it). A cloud session started from a pasted notebook whose master is elsewhere gives the whole notebook as a message for that place at wrap-up, even when its commit is pushed.
- The file given for a computer folder is compared with the highest Version the chat read or gave, so a copy the chat itself saved there doesn't send you on a detour; it says to replace the Files copy only if the project's Files section holds one. A notebook pasted from elsewhere into Claude Code on your computer, or into a chat working in a folder you picked with no Claude Project, is saved into the folder, which becomes the master.
- After "stop using context-keeper", a plain "save" or a goodbye that would wrap up also turns it back on.
- After "Stop updating it in this chat", a plain "save" or a goodbye that would wrap up also saves nothing and asks "Update it now" / "Leave it".
- Saying the chat is too long or keeps hitting the limit as a new chat's first message gets the one line on why, with no "Save and start a new chat" button, since there is nothing to save yet.
- A handover pasted as a chat's first message that is older than the notebook no longer skips the question about a last chat that may have ended without a handover.
- Downloaded notebook: the keep-this-file step says your computer may name it PROJECT_CONTEXT (1), to attach the newest one and delete older downloads. If the latest notebook asked for at the start never comes, the file given at wrap-up says once that it may miss what only the newer one held.
- Claude Code with the notebook kept in git: a clone on another computer counts as the same place, so switching computers no longer rewrites the notebook's place line.
- Cloud sessions: a notebook that arrives by git and names a Claude Project keeps that place too, and each wrap-up also gives the whole notebook as a message to paste into that Project.
- Cloud sessions: a pasted handover that lists only changes asks you to paste the notebook's text, not to put the file in a folder.
- README: in a cloud session the Claude Project stays the notebook's home, and each wrap-up gives a message to paste into a new chat there.

## [1.1.0] - 2026-12-14

Fixes from the first real projects after the 1.0.0 release.

### Added
- One-time setup of up to three button questions: Claude plan, where the notebook lives (only when there is a real choice), and history. Saved in a new `Settings:` line and never asked again unless the user says something changed.
- Plan-aware size watch: Free and Pro keep early handovers; Max hands over later; Ultra and Enterprise only near the chat's real length or when earlier details are being dropped, and never for cost.
- Pick-up on "continue": where Claude can save the notebook into the Project or project folder, it does so at every wrap-up and the next chat needs no pasted message.
- One master copy rule, including copies under a subfolder such as `claude/`; a newer extra copy is merged before Claude offers to remove it.
- Questions when a new chat can't see the notebook, instead of starting a fresh one.
- In a chat that doesn't seem to be in a Claude Project, a one-time offer to move into one ("Move it to a project" / "I'm already in one" / "Stay here"), asked with the setup questions. Staying keeps working with a downloaded notebook and handover messages.
- Copy-ready names: a project name, and an optional name for each chat (`<Name>-1`, `-2`…) at setup and at every handover.
- Buttons and messages in the user's language.
- Off switch: "stop the size messages" turns the size watch off; "stop using context-keeper" goes quiet.
- Where Claude can search past chats, it finds the latest handover itself.
- Where Claude can save the notebook, it also saves quietly at the heads-up point, so a chat that ends suddenly loses nothing.
- Loads on "continue" in Claude Code and on phrases like "my chat is too long" or "I keep hitting my limit".

### Changed
- Choices must use the app's button tool when it has one (numbered list only as a fallback).
- Rare cases (duplicate notebooks, 1.0.0 upgrade, IMPORT, full log) and the template moved to `references/`, read only when needed.
- A next step or rule that would send, publish, delete or pay needs the user's tap first.
- In Claude Code the size table is ignored; it hands over after a larger task or when the app warns about context.
- Free no longer stops working at about 30,000 tokens; it offers a new chat instead.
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
