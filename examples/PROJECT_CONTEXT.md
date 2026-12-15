# PROJECT_CONTEXT.md
Version: 3 | Session: 3 | Saved: 2026-12-14
Settings: Name Trip splitter | Plan Free | Master copy PROJECT_CONTEXT.md in this Project | History key decisions only | Size watch on | Update notice none
Kept by the context-keeper skill. In a new chat in this project, type continue (with a downloaded master copy: attach this file and paste the handover message).

## Project
- What it is (one line): One-page web tool that splits shared trip expenses between friends
- Who uses it: The owner and 4 friends, on phones
- Done looks like: Add expenses, see who owes whom, export CSV, live on a free static host
- Tools, data, how to run: Plain HTML/CSS/JS in one file, saved in the browser, no backend

## Work files
| File | Master copy lives in | In Files section? | Last changed |
|---|---|---|---|
| index.html | Owner's PC, tools/splitter folder | yes | session 2 |
| sample-trip.csv | Owner's PC | no | - |

## Rules
- One task per chat.

## Where things stand
- Screens agreed; add-expense form and expense list work on phones.

## Next steps
1. Write the split logic and the balances tab
2. CSV export and styling
3. Test on two phones and deploy

## Key decisions (latest first)
- Save data in the browser: works offline on phones
- One HTML file, no backend: zero hosting cost, no login
