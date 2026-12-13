# PROJECT_CONTEXT.md
Version: 5 | Session: 5 | Saved: 2026-12-13
Kept by the context-keeper skill. Start any new chat in this project; it picks up from here.

## Project
- What it is: One-page web tool that splits shared trip expenses between friends
- Who uses it: The owner and 4 friends, on phones
- Done looks like: Add expenses, see who owes whom, export CSV, live on a free static host
- Tools, data, how to run: Plain HTML/CSS/JS in one file, localStorage, no backend

## Work files
| File | Master copy lives in | In Files section? | Last changed |
|---|---|---|---|
| index.html | User's PC (D:/tools/splitter) | yes | session 5 |
| sample-trip.csv | User's PC | yes | session 4 |

## Rules
- One task per chat; keep work files on the PC unless the next task needs them

## Where things stand
- Finished: Requirements and layout, Expense form and list, Split logic and balances, CSV export and styling, Testing and deploy
- Last chat: Tested on Android and iPhone; Deployed to free static hosting

## Next steps
1. Done. Collect friends' feedback after the next trip

## Live decisions (older ones in PROJECT_HISTORY.md)
- Save data in localStorage
- Store amounts as whole cents
- Greedy settle-up (largest debtor pays largest creditor)
- Export with a Blob download link
- Keep version number in page footer
