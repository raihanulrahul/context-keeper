# Walkthrough: a small project across three chats

This example follows someone building a one-page expense splitter on claude.ai's free plan, where Claude can't save files into the project by itself. Claude's replies are shortened here; the shape is what matters. On paid plans where Claude can save into the project, the handover steps below shrink to "open a new chat and type continue".

## Chat 1: setting up

The project is new and its Files section is empty.

> **You:** Use context-keeper. I want to build a small web page that splits trip expenses between friends.
>
> **Claude:** I'll keep this project's notes so you can work in short chats. You never need commands, and every reply ends with a Next: line.
> *[buttons]* Which Claude plan are you on? **Free** · **Pro or Team** · **Max** · **Ultra or Enterprise**
> *[buttons]* How much history should I keep? **Key decisions only (recommended)** · **Also keep a full log**
>
> Next: Tap your answers above.

You tap **Free** and **Key decisions only**. Claude fills in the notebook from what you've said, gives you `PROJECT_CONTEXT.md` to download, and says:

> In the Files section, upload this file. The name must be exactly PROJECT_CONTEXT.md.

Then it starts on the first task. Every reply ends with one Next: line.

## The chat gets long

On the free plan, after a while Claude adds one line to a reply:

> Heads-up: this chat is about 18,000 tokens. On the free plan I'll hand over at about 24,000.

In the first reply that passes the handover point, it finishes the step in hand and wraps up. (On Max, Ultra and Enterprise this happens much later, and never just to save usage.)

## The handover

> **Claude:** This chat has reached about 24,000 tokens, so I'm handing over now.
>
> ```
> CONTINUE (version 1, session 2)
> Where things stand: page skeleton with three tabs works on a phone.
> Next step: build the add-expense form and the expense list.
> Decisions since the file was saved:
> - One HTML file, no backend.
> Work files changed since the file was saved:
> - index.html (full copy above)
> ```
>
> Next: Open a new chat in this project and paste the message above.

Nothing important changed in the plan, so the notebook isn't given again this time; the handover carries the changes. If you ask something else in this chat, Claude answers and points to the message above instead of printing it again.

## Chat 2: picking up

You open a new chat in the same project and paste the block.

> **Claude:** Picking up: skeleton done, next is the add-expense form. I'll start with the form fields.
> …
> Next: Open index.html on your phone and tell me if the form fits the screen.

If you type just "continue" instead, Claude asks once, with buttons, whether you have a handover message to paste or it should carry on from the notebook.

## Chat 3 and onwards

At a real milestone (a finished part of the project, a major decision, or every three handovers), Claude gives you a fresh `PROJECT_CONTEXT.md` with the exact steps to swap it. If the version in a pasted handover doesn't match the notebook in your project, Claude tells you in one line which one is old.

Any time, you can ask "where are we?" and get three lines: where things stand, the next step, and anything Claude needs from you.

See [../examples/PROJECT_CONTEXT.md](../examples/PROJECT_CONTEXT.md) and [../examples/handover.txt](../examples/handover.txt) for complete sample files.
