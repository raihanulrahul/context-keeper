# PROJECT_CONTEXT.md
Version: 2 | Session: 2 | Saved: 2026-12-13
Kept by the context-keeper skill. Start any new chat in this project; it picks up from here.

## Project
- What it is: One-page web tool that splits shared trip expenses between friends
- Who uses it: The owner and 4 friends, on phones
- Done looks like: Add expenses, see who owes whom, export CSV, live on a free static host
- Tools, data, how to run: Plain HTML/CSS/JS in one file, localStorage, no backend

## Work files
| File | Master copy lives in | In Files section? | Last changed |
|---|---|---|---|
| index.html | User's PC (D:/tools/splitter) | yes | session 2 |
| sample-trip.csv | User's PC | no | - |

## Rules
- One task per chat; keep work files on the PC unless the next task needs them

## Where things stand
- Finished: Requirements and layout, Expense form and list
- Last chat: Add-expense form with payer, amount, people; Expense list with edit and delete

## Next steps
1. Write the split logic and the balances tab
2. Then: CSV export and styling
3. Then: Testing and deploy

## Live decisions (older ones in PROJECT_HISTORY.md)
- One HTML file, no backend
- Save data in localStorage
- Store amounts as whole cents
