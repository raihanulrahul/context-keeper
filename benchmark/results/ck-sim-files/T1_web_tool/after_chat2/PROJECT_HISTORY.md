# PROJECT_HISTORY.md
Opened only when an old decision or detail matters.

## Decisions (do not reopen without a reason)
- 2026-12-13 (s1): One HTML file, no backend, because owner wants zero hosting cost and no login
- 2026-12-13 (s1): Save data in localStorage, because works offline on phones
- 2026-12-13 (s2): Store amounts as whole cents, because avoids floating point rounding errors

## Known issues
- s2: Dates showed 'Invalid Date' on iPhone - fixed: switched to iso format with t separator

## Session log (latest first)
- 2026-12-13, session 2: Add-expense form with payer, amount, people; Expense list with edit and delete.
- 2026-12-13, session 1: Agreed the screens: trip, expenses, balances; Built the page skeleton with three tabs.
