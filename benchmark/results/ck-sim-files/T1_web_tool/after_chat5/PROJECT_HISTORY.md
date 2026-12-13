# PROJECT_HISTORY.md
Opened only when an old decision or detail matters.

## Decisions (do not reopen without a reason)
- 2026-12-13 (s1): One HTML file, no backend, because owner wants zero hosting cost and no login
- 2026-12-13 (s1): Save data in localStorage, because works offline on phones
- 2026-12-13 (s2): Store amounts as whole cents, because avoids floating point rounding errors
- 2026-12-13 (s3): Greedy settle-up (largest debtor pays largest creditor), because fewest payments for small groups
- 2026-12-13 (s4): Export with a Blob download link, because works on phones without a server
- 2026-12-13 (s5): Keep version number in page footer, because lets friends confirm they have the latest page

## Known issues
- s2: Dates showed 'Invalid Date' on iPhone - fixed: switched to iso format with t separator
- s3: Balances off by 1 cent with 3 people - fixed: assign leftover cents to payer
- s4: Taka sign garbled in Excel - fixed: prepend utf-8 bom to the csv

## Session log (latest first)
- 2026-12-13, session 5: Tested on Android and iPhone; Deployed to free static hosting.
- 2026-12-13, session 4: CSV export of expenses and balances; Mobile styling and dark mode.
- 2026-12-13, session 3: Equal and custom-share split; Balances tab with minimal set of payments.
- 2026-12-13, session 2: Add-expense form with payer, amount, people; Expense list with edit and delete.
- 2026-12-13, session 1: Agreed the screens: trip, expenses, balances; Built the page skeleton with three tabs.
