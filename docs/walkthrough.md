# Walkthrough: a small project across three chats

This example follows someone building a one-page expense splitter on claude.ai's free plan, where Claude can't save files into the project by itself. Claude's replies are shortened here; the shape is what matters. On paid plans where Claude can save into the project, the handover steps below shrink to "open a new chat and type continue".

## Chat 1: setting up

The project is new and its Files section is empty.

> **You:** Use context-keeper. I want to build a small web page that splits trip expenses between friends.
>
> **Claude:** I'll keep this project's notes so you can work in short chats. You never need commands: in a new chat in this project, just type continue to pick up (or paste the message I give you). Every reply ends with a Next: line. Before leaving a chat, say I'm done so I can give you everything to carry over.
>
> Next: Tap your answer below.
> *[buttons]* Which Claude plan are you on? Not sure? Type not sure. **Free** · **Pro or Team** · **Max** · **Ultra or Enterprise**
> *[buttons]* How much history should I keep? **Key decisions only (recommended)** · **Also keep a full log**

(In a brand-new, empty project Claude may also ask whether the chat is in a project; you'd tap **I'm already in one**.)

You tap **Free** and **Key decisions only**. Claude fills in the notebook from what you've said, gives you `PROJECT_CONTEXT.md` to download, and says:

> In the Files section, upload this file. The name must be exactly PROJECT_CONTEXT.md (if your download says PROJECT_CONTEXT (1), delete only the (1)).
>
> Name this chat: `Trip splitter-1`

Then it starts on the first task. Every reply ends with one Next: line.

## The chat gets long

On the free plan, the size marks count from the chat's starting size (about 16,000 tokens here: the skill's own text and your first message), so the skill itself doesn't use them up. Once the chat has grown by about 18,000 tokens, Claude adds one line to a reply:

> Heads-up: this chat is about 34,000 tokens. I'll hand over after the first task I finish past about 40,000. Say I'm done before you leave, so I can give you the handover.

In the first reply that passes the handover point, it finishes the step in hand and wraps up. (On Max, Ultra and Enterprise this happens much later, and never just to save usage.)

## The handover

> **Claude:** This chat has reached about 40,000 tokens, so I'm handing over now. Here's the updated notebook (it replaces the copy from setup) and index.html.
>
> Name the new chat: `Trip splitter-2`
>
> ```
> CONTINUE (version 2, session 2, 2026-12-14)
> Project: Trip splitter
> Where things stand: page skeleton with three tabs works on a phone.
> Next step: build the add-expense form and the expense list.
> Decisions since the file was saved:
> - One HTML file, no backend.
> Work files changed since the file was saved:
> - index.html (full copy above)
> ```
>
> Next: In the Files section, delete the old PROJECT_CONTEXT.md, upload the new one and index.html, then open a new chat from this project's page and paste the CONTINUE message above (use the block's copy button; typing only continue would miss this chat's changes).

This first chat gives the notebook again because work was finished after the setup copy. In later chats, a handover message alone usually carries the changes. If you ask something else in this chat, Claude answers and points to the message above instead of printing it again. (Where Claude can save into your project by itself, copies it saves mid-chat say `Session: 1 (open)` until the handover.)

## Chat 2: picking up

You open a new chat in the same project and paste the block.

> **Claude:** Picking up: skeleton done, next is the add-expense form. I'm using index.html from the Files section (last changed in session 1); if you have a newer copy, attach it before you use my result.
> …
> Before you leave, say I'm done so I can give you the handover.
>
> Next: Open index.html on your phone and tell me if the form fits the screen.

If you type just "continue" instead, Claude carries on from the notebook and adds one line: "If you have a newer handover message (the CONTINUE message), paste it any time. Before you leave, say I'm done so I can give you the handover."

If the notebook shows the last chat never wrapped up (its session is still marked open), Claude does no step yet. It says no handover message was pasted, so the notebook may be behind, and asks with buttons: **I'll paste what changed** · **Nothing newer, carry on**.

## Chat 3 and onwards

At a real milestone (a finished part of the project, a major decision, or every three handovers), Claude gives you a fresh `PROJECT_CONTEXT.md` with the exact steps to swap it. If the version in a pasted handover doesn't match the notebook in your project, Claude tells you in one line which one is old.

Any time, you can ask "where are we?" and get three lines: where things stand, the next step, and anything Claude needs from you.

See [../examples/PROJECT_CONTEXT.md](../examples/PROJECT_CONTEXT.md) and [../examples/handover.txt](../examples/handover.txt) for complete sample files.
