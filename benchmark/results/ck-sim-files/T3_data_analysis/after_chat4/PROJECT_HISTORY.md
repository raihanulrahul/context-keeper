# PROJECT_HISTORY.md
Opened only when an old decision or detail matters.

## Decisions (do not reopen without a reason)
- 2026-12-13 (s1): Work from the full file each chat, keep only a 15-row sample in the project, because 40k rows would fill every message
- 2026-12-13 (s2): Keep the latest record for duplicate IDs, because later rows carry the final status
- 2026-12-13 (s2): Drop rows with blank dates from the trend only, because they still count in cause totals
- 2026-12-13 (s3): Use complaints per 1,000 units sold, not raw counts, because sales grew 40% over the year

## Known issues
- s1: Upload of the 9 MB xlsx was slow - fixed: saved as csv, 4 mb
- s2: Pivot double-counted merged models - fixed: normalised model names before grouping

## Session log (latest first)
- 2026-12-13, session 4: One-page summary written; Exported cleaned CSV and summary.
- 2026-12-13, session 3: Trend chart by month; Top-10 causes table and Pareto chart.
- 2026-12-13, session 2: Cleaning rules applied; Monthly pivot by model.
- 2026-12-13, session 1: Loaded the sheet and profiled 14 columns; Found data quality issues.
