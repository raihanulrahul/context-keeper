# context-keeper: special cases

Read the section you need; the rest of the skill still applies.

## More than one PROJECT_CONTEXT.md

You may find copies in the Project and a folder, or under a subfolder such as claude/ (where some save tools put files). One notebook with git conflict markers counts as two copies: SKILL.md, Rollbacks.
Copies are the same notebook only if their Settings Name (or, without one, their "What it is" line) clearly name the same project (ignore letter case and small wording; a Name may be short for the What it is line). If they differ, merge nothing (unless the user asks to merge the two projects: then merge the other into the one they pick, as rule 2): ask with one button per name which project this chat is for. Never save one project's notebook over the other's file: when both sit at the same path, give the picked project's file under its own name and ask the user to move the other one out (to its own project or folder) first. A second, separate project the user asks for gets its own Claude Project or folder: give its PROJECT_CONTEXT.md and the steps, as IMPORT rule 3.
1. The master is at the place its Settings line names; any copy in this Project (top level or a subfolder) counts as the same place. Within that place, or if none is named, the master is the copy you can write yourself; if you can write both or neither, the one with the higher Version; if their Versions are equal, the top-level copy. Paths that differ only in slash style or letter case are the same place.
2. If another copy has a higher Version than the master, merge what it adds into the master and save it with that higher Version + 1, and say so in one line; where you can't write the master, give the merged file with Next: replace the copy in the Files section with it. A copy with an equal or lower Version: if it has notes the master lacks (not ones the master shows as finished or replaced), list them and ask with buttons "Add them" / "Leave them out" before rule 3; otherwise ignore it.
3. Offer buttons: "Remove the extra copy" / "Not now". If you can't delete files, skip the buttons and name the copy for the user to delete by its place, Version and Saved date; if two copies share one name and place, say to delete both and upload the file you give now. A copy only attached to this chat is never the extra one: never ask to remove an attachment.
4. Never update two copies.

## File made or last saved by an older version (no Settings line)

1. SKILL.md START step 3 covers the plan question and the Settings line: ask the plan (outside Claude Code) and, where START step 3 says so, the full-log question, as buttons, in the first reply, and never save the file without the Settings line.
2. Treat "Live decisions" as Key decisions and keep any "Project-specific notes" section and any other section the template doesn't have.
3. Read PROJECT_HISTORY.md only if it is attached or in the Files section. If it's in the Files section, carry still-open decisions and known issues into Where things stand in the first save that adds the Settings line (where you can't write the file, the file you give at this chat's DONE). Then, if you saved it yourself, ask the user to download PROJECT_HISTORY.md, keep it, and remove it from the Files section; if you gave a file to upload, "replace PROJECT_CONTEXT.md, then download PROJECT_HISTORY.md, keep it and delete it from the Files section" is one Next: step. With a full log on Max, Ultra or Enterprise, leave it there.
4. Older versions counted Session as the chat that wrote the file; from now on it is the chat that picks it up (START step 6 gives this chat's number; saves during a chat carry "(open)").

## IMPORT (moving an existing chat into a project)

1. If a PROJECT_CONTEXT.md already exists here, don't set up again: add what this chat adds to it, keep its settings, and save it as Version + 1. Otherwise use this chat as the source. Ask only SETUP's Plan, place and History questions, never its Project question (say "a Claude Project", since this chat may be outside one), then fill the template.
2. For each work file: if last changed here, give it in full; if a newer copy may exist elsewhere, say so and ask for that copy.
3. Give the steps as one Next: open or create a project (give its name in a code block); put the context file where the user chose (save it yourself if you can), written as DONE writes it (the next chat's Session, 2 for a new file, without "(open)"); upload only the work files the next task needs; open a new chat there and type continue. Stop using this old chat.

## Full log (only if the Settings line says so)

- PROJECT_HISTORY.md holds older decisions, known issues and one dated line per session, latest first; fold lines older than 20 sessions into one "Earlier" line.
- Keep it next to the master copy, except on Free and Pro or Team when the master is in a Project: then the user keeps it on their computer, because Project files are re-sent with every message. Write or give it at DONE only, and only when it changed.
- Where its place (the bullet above) is one you can write, just write it. Otherwise, the first time (the Work files table doesn't list PROJECT_HISTORY.md yet, and neither the notebook nor the user says one already exists; if one may exist, add it to the table and give only the new lines), give the whole PROJECT_HISTORY.md as a download, say where to keep it, and add it to the Work files table (at the place the bullet above names). After that, if PROJECT_HISTORY.md isn't attached or in the Files section in this chat, never give a whole history file; give only the new lines in a code block and say to paste them at the top of their copy.
- If an old decision matters, ask the user to attach PROJECT_HISTORY.md for this chat only.
- Full log turned off: set History to key decisions only, take PROJECT_HISTORY.md out of the Work files table and say their copy is theirs to keep; if it is in the Files section, they download it first before removing it. A changelog the user asks for is a work file, not this setting.
