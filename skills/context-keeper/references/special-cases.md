# context-keeper: special cases

Read the section you need; the rest of the skill still applies.

## More than one PROJECT_CONTEXT.md

You may find copies in the Project and a folder, or under a subfolder such as claude/ (where some save tools put files).
Copies are the same notebook only if their Settings Name (or, without one, their "What it is" line) clearly name the same project (ignore letter case and small wording; a Name may be short for the What it is line). If they differ, merge nothing: ask with one button per name which project this chat is for. Never save one project's notebook over the other's file: when both sit at the same path, give the picked project's file under its own name and ask the user to move the other one out (to its own project or folder) first.
1. The master is at the place its Settings line names; any copy in this Project (top level or a subfolder) counts as the same place. Within that place, or if none is named, the master is the copy you can write yourself; if you can write both or neither, the one with the higher Version; if their Versions are equal, the top-level copy.
2. If another copy has a higher Version than the master, merge what it adds into the master and save it with that higher Version + 1, and say so in one line. Ignore a copy with an equal or lower Version.
3. Offer buttons: "Remove the extra copy" / "Not now". If you can't delete files, skip the buttons and name the exact copy for the user to delete.
4. Never update two copies.

## File made or last saved by an older version (no Settings line)

1. SKILL.md START step 3 covers the plan question and the Settings line: ask only the plan (outside Claude Code), as buttons, in the first reply, and never save the file without the Settings line.
2. Treat "Live decisions" as Key decisions and keep any "Project-specific notes" section and any other section the template doesn't have.
3. Read PROJECT_HISTORY.md only if it is attached or in the Files section. If it's in the Files section, carry still-open decisions and known issues into Where things stand in the first save that adds the Settings line (where you can't write the file, the file you give at this chat's DONE). If you saved it yourself, ask the user to remove PROJECT_HISTORY.md from the Files section; if you gave a file to upload, "replace PROJECT_CONTEXT.md, then delete PROJECT_HISTORY.md" is one Next: step.
4. Older versions counted Session as the chat that wrote the file; from now on it is the chat that picks it up (START step 6 gives this chat's number; saves during a chat carry "(open)").

## IMPORT (moving an existing chat into a project)

1. If a PROJECT_CONTEXT.md already exists here, don't set up again: add what this chat adds to it, keep its settings, and save it as Version + 1. Otherwise use this chat as the source. Ask only SETUP's settings (say "a Claude Project", since this chat may be outside one), then fill the template.
2. For each work file: if last changed here, give it in full; if a newer copy may exist elsewhere, say so and ask for that copy.
3. Give the steps as one Next: open or create a project (give its name in a code block); put the context file where the user chose (save it yourself if you can); upload only the work files the next task needs; open a new chat there and type continue. Stop using this old chat.

## Full log (only if the Settings line says so)

- PROJECT_HISTORY.md holds older decisions, known issues and one line per session, latest first; fold lines older than 20 sessions into one "Earlier" line.
- Keep it next to the master copy, except on Free and Pro or Team when the master is in a Project: then give it as a download, only when it changed, for the user to keep on their computer, because Project files are re-sent with every message.
- Where you can write the history file yourself, just write it. Otherwise, the first time (the Work files table doesn't list PROJECT_HISTORY.md yet, and neither the notebook nor the user says one already exists; if one may exist, add it to the table and give only the new lines), give the whole PROJECT_HISTORY.md as a download, say where to keep it, and add it to the Work files table (on the user's computer). After that, if PROJECT_HISTORY.md isn't attached or in the Files section in this chat, never give a whole history file; give only the new lines in a code block and say to paste them at the top of their copy.
- If an old decision matters, ask the user to attach PROJECT_HISTORY.md for this chat only.
