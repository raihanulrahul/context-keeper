# Walkthrough: a small project across three chats

This example follows someone building a one-page expense splitter on claude.ai's free plan. Claude's replies are shortened here; the shape is what matters.

## Chat 1: setting up

The project's **Instructions** box holds one line: `Use the context-keeper skill in every chat.` The Files section is empty.

> **You:** I want to build a small web page that splits trip expenses between friends.
>
> **Claude:** I'll keep this project's notes so you can work in short chats. You never need commands, and every reply ends with a Next: line.
> A few quick questions:
> 1. Who will use it, and on what devices?
> 2. Any tools you want to use or avoid?
> 3. What does "done" look like?
>
> Next: answer the three questions (short answers are fine).

You answer. Claude fills in the notebook, gives you `PROJECT_CONTEXT.md` to download, and says:

> In the Files section, upload PROJECT_CONTEXT.md. The name must stay exactly the same.
> Keep PROJECT_HISTORY.md on your PC.

Then it starts on the first task. Every reply ends with one Next: line.

## The chat gets long

After a while Claude adds one line to a reply:

> Heads-up: this chat is about 60% of a comfortable size. We can finish this step here.

Later, at about 80%, it wraps up by itself.

## The handover

> **Claude:** This chat is getting large, so I'm handing over now.
>
> ```
> CONTINUE (version 1, session 2)
> Where things stand: page skeleton with three tabs works on a phone.
> Next step: build the add-expense form and the expense list.
> Decisions since last save:
> - One HTML file, no backend.
> Work files changed since last save:
> - index.html (full copy above)
> ```
>
> Next: open a new chat in this project and paste the message above.

Nothing important changed in the plan, so the notebook isn't re-saved this time; the handover carries the changes. That keeps uploads to a minimum.

## Chat 2: picking up

You open a new chat in the same project and paste the block.

> **Claude:** Picking up: skeleton done, next is the add-expense form. I'll start with the form fields.
> …
> Next: open index.html on your phone and tell me if the form fits the screen.

If you had left an old `PROJECT_CONTEXT.md` in the Files section, Claude would notice that the pasted block expects a newer version and offer two buttons: **Fix it now** or **Continue anyway**.

## Chat 3 and onwards

At a real milestone (a finished part of the project, a major decision, or every three handovers), Claude gives you a fresh `PROJECT_CONTEXT.md` and, if it changed, `PROJECT_HISTORY.md`, with the exact steps to swap them.

Any time, you can ask "where are we?" and get three lines: where things stand, the next step, and anything Claude needs from you.

See [../examples/PROJECT_CONTEXT.md](../examples/PROJECT_CONTEXT.md) and [../examples/handover.txt](../examples/handover.txt) for complete sample files.
