"""Head-to-head simulation: context-keeper (CK) vs Planning with Files (PWF)
on claude.ai project chats. Token proxy: ceil(chars/4), same for both.
Writes every simulated file to OUT and a results.json.
"""
import json, math, os, re, sys

OUT = sys.argv[1]
CK_SKILL = sys.argv[2]
PWF_SKILL = sys.argv[3]
PWF_TPL = sys.argv[4]  # templates dir


def tok(s):
    return math.ceil(len(s) / 4)


def body_and_desc(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    fm, body = m.group(1), m.group(2)
    d = re.search(r'description:\s*"(.*?)"(?:\n|$)', fm, re.S).group(1)
    return body, d, t


CK_BODY, CK_DESC, _ = body_and_desc(CK_SKILL)
PWF_BODY, PWF_DESC, PWF_FULL = body_and_desc(PWF_SKILL)

# ---------------- conversation model (identical for both skills) -------------
TURNS = 10          # user messages per chat
USER_TOK = 60       # average user message
REPLY_TOK = 450     # average Claude reply doing the actual work
DATE = "2026-12-13"

# ---------------- three generic test tasks -----------------------------------
# Each session: done, decisions(list of (decision, why)), files changed,
# findings, errors(list of (error, fix)), tests, next, flags.
TASKS = {
 "T1_web_tool": {
  "title": "Expense splitter web page",
  "what": "One-page web tool that splits shared trip expenses between friends",
  "who": "The owner and 4 friends, on phones",
  "done_when": "Add expenses, see who owes whom, export CSV, live on a free static host",
  "tools": "Plain HTML/CSS/JS in one file, localStorage, no backend",
  "files": [("index.html", "User's PC (D:/tools/splitter)"), ("sample-trip.csv", "User's PC")],
  "phases": ["Requirements and layout", "Expense form and list", "Split logic and balances", "CSV export and styling", "Testing and deploy"],
  "sessions": [
   dict(done=["Agreed the screens: trip, expenses, balances", "Built the page skeleton with three tabs"],
        decisions=[("One HTML file, no backend", "Owner wants zero hosting cost and no login"), ("Save data in localStorage", "Works offline on phones")],
        files=["index.html"], findings=["Free static hosts accept a single index.html with no build step", "localStorage holds about 5 MB per site, far above need"],
        errors=[], tests=[("Open page on phone", "Three tabs show", "Three tabs show", "pass")],
        next="Build the add-expense form and the expense list", major=True),
   dict(done=["Add-expense form with payer, amount, people", "Expense list with edit and delete"],
        decisions=[("Store amounts as whole cents", "Avoids floating point rounding errors")],
        files=["index.html"], findings=["Safari parses 'YYYY-MM-DD hh:mm' dates as invalid; ISO with T works"],
        errors=[("Dates showed 'Invalid Date' on iPhone", "Switched to ISO format with T separator")],
        tests=[("Add 3 expenses", "List shows 3 rows", "3 rows", "pass"), ("Edit amount", "Total updates", "Total updates", "pass")],
        next="Write the split logic and the balances tab", major=False),
   dict(done=["Equal and custom-share split", "Balances tab with minimal set of payments"],
        decisions=[("Greedy settle-up (largest debtor pays largest creditor)", "Fewest payments for small groups")],
        files=["index.html"], findings=["Leftover cents go to the payer so totals always match"],
        errors=[("Balances off by 1 cent with 3 people", "Assign leftover cents to payer")],
        tests=[("3 people, 100.00 split", "33.34/33.33/33.33", "match", "pass"), ("Settle-up for 5 people", "<= 4 payments", "4", "pass")],
        next="Add CSV export and tidy the styling", major=True),
   dict(done=["CSV export of expenses and balances", "Mobile styling and dark mode"],
        decisions=[("Export with a Blob download link", "Works on phones without a server")],
        files=["index.html", "sample-trip.csv"], findings=["Excel needs a UTF-8 BOM to show the taka sign correctly"],
        errors=[("Taka sign garbled in Excel", "Prepend UTF-8 BOM to the CSV")],
        tests=[("Export CSV, open in Excel", "Columns and symbol correct", "correct after BOM", "pass")],
        next="Final test on two phones and deploy", major=False),
   dict(done=["Tested on Android and iPhone", "Deployed to free static hosting"],
        decisions=[("Keep version number in page footer", "Lets friends confirm they have the latest page")],
        files=["index.html"], findings=["Static host caches for 10 minutes; footer version shows updates"],
        errors=[], tests=[("Open live link on 2 phones", "Same data flow works", "works", "pass")],
        next="Done. Collect friends' feedback after the next trip", major=True),
  ]},
 "T2_report_deck": {
  "title": "Monthly QA report deck",
  "what": "12-slide monthly quality report deck built from the month's test workbook",
  "who": "Department head and managers in the monthly review",
  "done_when": "Deck reviewed, numbers checked against the workbook, exported to PDF",
  "tools": "PowerPoint deck, Excel workbook with monthly test results",
  "files": [("monthly-report.pptx", "User's PC (Reports/2026-11)"), ("test-results.xlsx", "User's PC"), ("last-month-deck.pptx", "User's PC")],
  "phases": ["Outline and data check", "Charts and detail slides", "Summary, review and export"],
  "sessions": [
   dict(done=["Agreed a 12-slide outline", "Checked the workbook has all 6 test categories"],
        decisions=[("Reuse last month's template and colours", "Managers compare month to month"), ("One chart per test category", "Keeps slides readable")],
        files=["monthly-report.pptx"], findings=["Category 'Noise' has 2 missing weeks in the workbook", "Pass rate formula in sheet 3 excludes retests"],
        errors=[], tests=[("Count rows per category", "All 6 present", "6 present, 2 weeks missing in Noise", "partial")],
        next="Build chart slides 3 to 8 from the workbook", major=True),
   dict(done=["Chart slides 3 to 8", "Defect table slide with top 5 causes"],
        decisions=[("Show retests as a separate bar", "Head asked to see first-pass yield")],
        files=["monthly-report.pptx", "test-results.xlsx"], findings=["First-pass yield is 91.4%, overall pass 96.8%", "Top cause: sealing defects, 31% of fails"],
        errors=[("Chart colours did not match the template", "Applied template theme colours to all charts")],
        tests=[("Totals on slide 4 vs workbook", "Equal", "Equal", "pass")],
        next="Write summary slides, review numbers and export PDF", major=True),
   dict(done=["Summary and actions slides", "Full number check and PDF export"],
        decisions=[("Flag the Noise data gap on the summary slide", "Avoid a wrong conclusion in the review")],
        files=["monthly-report.pptx"], findings=["All 23 numbers on slides match the workbook"],
        errors=[], tests=[("Cross-check every number", "All match", "23/23", "pass")],
        next="Done. Send the PDF to the department head", major=True),
  ]},
 "T3_data_analysis": {
  "title": "Complaint data analysis",
  "what": "Analysis of a 40,000-row complaint spreadsheet: trends and top causes",
  "who": "The owner, for a management summary",
  "done_when": "Cleaned data, monthly trend, top-10 causes, one-page summary",
  "tools": "Excel/CSV, Python (pandas) in the chat's analysis tool",
  "files": [("complaints-2026.xlsx", "User's PC (40,000 rows, 9 MB)"), ("cleaned.csv", "Made in chat, saved to PC"), ("summary.docx", "Made in chat")],
  "phases": ["Load and profile", "Clean and pivot", "Trend and causes", "Summary and export"],
  "sessions": [
   dict(done=["Loaded the sheet and profiled 14 columns", "Found data quality issues"],
        decisions=[("Work from the full file each chat, keep only a 15-row sample in the project", "40k rows would fill every message")],
        files=[], findings=["3.1% of rows have a blank complaint date", "412 duplicate complaint IDs", "Model names written 3 ways (spaces, dashes, case)", "Date range Jan to Nov 2026"],
        errors=[("Upload of the 9 MB xlsx was slow", "Saved as CSV, 4 MB")],
        tests=[("Row count after load", "40,000", "40,000", "pass")],
        next="Write cleaning rules and build the monthly pivot", major=True, paste=True),
   dict(done=["Cleaning rules applied", "Monthly pivot by model"],
        decisions=[("Keep the latest record for duplicate IDs", "Later rows carry the final status"), ("Drop rows with blank dates from the trend only", "They still count in cause totals")],
        files=["cleaned.csv"], findings=["After cleaning 39,588 rows remain", "Monthly volume peaks in July (5,210)"],
        errors=[("Pivot double-counted merged models", "Normalised model names before grouping")],
        tests=[("Sum of pivot = cleaned rows", "39,588", "39,588", "pass")],
        next="Build the trend chart and the top-10 causes", major=True),
   dict(done=["Trend chart by month", "Top-10 causes table and Pareto chart"],
        decisions=[("Use complaints per 1,000 units sold, not raw counts", "Sales grew 40% over the year")],
        files=["cleaned.csv"], findings=["Top 3 causes are 58% of complaints", "Rate per 1,000 fell from 4.2 to 3.1 after June"],
        errors=[], tests=[("Top-10 share adds up", "<= 100%", "83%", "pass")],
        next="Write the one-page summary and export files", major=False),
   dict(done=["One-page summary written", "Exported cleaned CSV and summary"],
        decisions=[], files=["summary.docx"], findings=["Summary checked against pivot numbers"],
        errors=[], tests=[("Numbers in summary vs pivot", "Match", "Match", "pass")],
        next="Done. Present the summary", major=True),
  ]},
}

# ---------------- context-keeper renderers ----------------------------------

def ck_context(t, s_idx, version, state):
    sess = t["sessions"][s_idx]
    rows = []
    for f, where in t["files"]:
        changed = [i + 1 for i, s in enumerate(t["sessions"][: s_idx + 1]) if f in s["files"]]
        last = f"session {changed[-1]}" if changed else "-"
        inproj = "sample only" if (f.endswith(".xlsx") and t["title"].startswith("Complaint")) else ("no" if f.endswith((".pptx", ".xlsx")) else ("yes" if changed and changed[-1] >= s_idx else "no"))
        rows.append(f"| {f} | {where} | {inproj} | {last} |")
    alldec = [d for s in t["sessions"][: s_idx + 1] for d in s["decisions"]]
    live = alldec[-5:]
    nxt_idx = s_idx + 1
    nexts = [sess["next"]] + [f"Then: {p}" for p in t["phases"][nxt_idx + 1 : nxt_idx + 3]]
    lines = [
        "# PROJECT_CONTEXT.md",
        f"Version: {version} | Session: {s_idx + 1} | Saved: {DATE}",
        "Kept by the context-keeper skill. Start any new chat in this project; it picks up from here.",
        "", "## Project",
        f"- What it is: {t['what']}", f"- Who uses it: {t['who']}",
        f"- Done looks like: {t['done_when']}", f"- Tools, data, how to run: {t['tools']}",
        "", "## Work files", "| File | Master copy lives in | In Files section? | Last changed |", "|---|---|---|---|", *rows,
        "", "## Rules", "- One task per chat; keep work files on the PC unless the next task needs them",
        "", "## Where things stand", f"- Finished: {', '.join(t['phases'][: s_idx + 1])}", f"- Last chat: {'; '.join(sess['done'])}",
        "", "## Next steps", *[f"{i + 1}. {n}" for i, n in enumerate(nexts)],
        "", "## Live decisions (older ones in PROJECT_HISTORY.md)", *[f"- {d}" for d, _ in live],
    ]
    return "\n".join(lines) + "\n"


def ck_history(t, s_idx):
    decs = [(i + 1, d, w) for i, s in enumerate(t["sessions"][: s_idx + 1]) for d, w in s["decisions"]]
    issues = [(i + 1, e, f) for i, s in enumerate(t["sessions"][: s_idx + 1]) for e, f in s["errors"]]
    log = [f"- {DATE}, session {i + 1}: {'; '.join(s['done'])}." for i, s in enumerate(t["sessions"][: s_idx + 1])][::-1]
    lines = ["# PROJECT_HISTORY.md", "Opened only when an old decision or detail matters.", "",
             "## Decisions (do not reopen without a reason)", *[f"- {DATE} (s{i}): {d}, because {w.lower()}" for i, d, w in decs],
             "", "## Known issues", *([f"- s{i}: {e} - fixed: {f.lower()}" for i, e, f in issues] or ["- none"]),
             "", "## Session log (latest first)", *log]
    return "\n".join(lines) + "\n"


def ck_handover(t, s_idx, version, since_save):
    sess = t["sessions"][s_idx]
    lines = [f"CONTINUE (version {version}, session {s_idx + 2})",
             f"Project: {t['title']}.",
             f"Where things stand: {'; '.join(sess['done'])}.",
             f"Next step: {sess['next']}."]
    if since_save:
        decs = [d for s in since_save for d, _ in s["decisions"]]
        files = sorted({f for s in since_save for f in s["files"]})
        if decs:
            lines.append("Decisions since last save: " + "; ".join(decs) + ".")
        if files:
            lines.append("Work files changed since last save: " + ", ".join(files) + ".")
    return "```\n" + "\n".join(lines) + "\n```\n"

# ---------------- planning-with-files renderers -----------------------------

TPL_PLAN = open(os.path.join(PWF_TPL, "task_plan.md"), encoding="utf-8").read()
TPL_FIND = open(os.path.join(PWF_TPL, "findings.md"), encoding="utf-8").read()
TPL_PROG = open(os.path.join(PWF_TPL, "progress.md"), encoding="utf-8").read()


def guidance_lines(tpl):
    """Template sentences that explain how to use a section (kept in 'as shipped' variant)."""
    out = {}
    cur = None
    for line in tpl.splitlines():
        if line.startswith("#"):
            cur = line.strip()
            out[cur] = []
        elif cur and line and not line.startswith(("-", "|", "[", "*", "1.", "2.", "Phase", "###")) and not line.startswith("---"):
            out[cur].append(line)
    return out


G_PLAN, G_FIND, G_PROG = guidance_lines(TPL_PLAN), guidance_lines(TPL_FIND), guidance_lines(TPL_PROG)


def g(gmap, head, keep):
    return (gmap.get(head, []) + [""]) if keep and gmap.get(head) else []


def pwf_plan(t, s_idx, keep):
    cur = s_idx + 1  # next phase index
    L = [f"# Task Plan: {t['title']}", ""]
    if keep:
        L += [G_PLAN.get("# Task Plan: [Brief Description]", [""])[0], ""]
    L += ["## Goal", ""] + g(G_PLAN, "## Goal", keep) + [t["done_when"] + ".", ""]
    L += ["## Next Step", ""] + g(G_PLAN, "## Next Step", keep) + [t["sessions"][s_idx]["next"] + ".", ""]
    L += ["## Current Phase", ""] + g(G_PLAN, "## Current Phase", keep) + [f"Phase {min(cur + 1, len(t['phases']))}", ""]
    L += ["## Phases", ""] + g(G_PLAN, "## Phases", keep)
    for i, ph in enumerate(t["phases"]):
        L.append(f"### Phase {i + 1}: {ph}")
        L.append("")
        if i <= s_idx:
            for d in t["sessions"][i]["done"]:
                L.append(f"- [x] {d}")
            L.append("- [x] Record results in progress.md")
            st = "complete"
        else:
            L += [f"- [ ] {ph}: build", f"- [ ] {ph}: verify", "- [ ] Record results in progress.md"]
            st = "in_progress" if i == cur else "pending"
        L.append(f"- **Status:** {st}")
        L.append("")
    L += ["## Key Questions", ""] + g(G_PLAN, "## Key Questions", keep) + ["1. Any requirement still unclear? None open.", ""]
    L += ["## Decisions Made", ""] + g(G_PLAN, "## Decisions Made", keep) + ["| Decision | Rationale |", "|----------|-----------|"]
    for s in t["sessions"][: s_idx + 1]:
        for d, w in s["decisions"]:
            L.append(f"| {d} | {w} |")
    L += ["", "## Errors Encountered", ""] + g(G_PLAN, "## Errors Encountered", keep) + ["| Error | Attempt | Resolution |", "|-------|---------|------------|"]
    for s in t["sessions"][: s_idx + 1]:
        for e, f in s["errors"]:
            L.append(f"| {e} | 1 | {f} |")
    if keep:
        L += ["", "## Notes", "", "- Update phase status as work progresses: `pending` to `in_progress` to `complete`.",
              "- Re-read the goal and next step before major decisions.", "- Log errors promptly so failed approaches are not repeated."]
    return "\n".join(L) + "\n"


def pwf_findings(t, s_idx, keep):
    L = ["# Findings & Decisions", ""]
    if keep:
        L += [G_FIND["# Findings & Decisions"][0], ""]
    L += ["## Requirements", ""] + g(G_FIND, "## Requirements", keep) + [f"- {t['what']}", f"- Users: {t['who']}", f"- Done when: {t['done_when']}", f"- Tools: {t['tools']}", ""]
    L += ["## Research Findings", ""] + g(G_FIND, "## Research Findings", keep)
    for i, s in enumerate(t["sessions"][: s_idx + 1]):
        for f in s["findings"]:
            L.append(f"- (session {i + 1}) {f}")
    L += ["", "## Technical Decisions", ""] + g(G_FIND, "## Technical Decisions", keep) + ["| Decision | Rationale |", "|----------|-----------|"]
    for s in t["sessions"][: s_idx + 1]:
        for d, w in s["decisions"]:
            L.append(f"| {d} | {w} |")
    L += ["", "## Issues Encountered", ""] + g(G_FIND, "## Issues Encountered", keep) + ["| Issue | Resolution |", "|-------|------------|"]
    for s in t["sessions"][: s_idx + 1]:
        for e, f in s["errors"]:
            L.append(f"| {e} | {f} |")
    L += ["", "## Resources", ""] + g(G_FIND, "## Resources", keep) + [f"- {f}: {w}" for f, w in t["files"]]
    if keep:
        L += ["", "## Visual/Browser Findings", "", G_FIND["## Visual/Browser Findings"][0], "", "-", "", "---", "",
              "*Update this file regularly during research so important evidence remains available after context changes.*"]
    return "\n".join(L) + "\n"


def pwf_progress(t, s_idx, keep):
    L = ["# Progress Log", ""]
    if keep:
        L += [G_PROG["# Progress Log"][0], ""]
    for i, s in enumerate(t["sessions"][: s_idx + 1]):
        L += [f"## Session: {DATE} (session {i + 1})", "", f"### Phase {i + 1}: {t['phases'][i]}", "",
              "- **Status:** complete", f"- **Started:** {DATE}T09:00:00", "- Actions taken:"]
        L += [f"  - {d}" for d in s["done"]]
        L += ["- Files created/modified:"] + ([f"  - {f}" for f in s["files"]] or ["  - none"]) + [""]
    L += ["## Test Results", ""] + g(G_PROG, "## Test Results", keep) + ["| Test | Input | Expected | Actual | Status |", "|------|-------|----------|--------|--------|"]
    for s in t["sessions"][: s_idx + 1]:
        for tn, exp, act, st in s["tests"]:
            L.append(f"| {tn} | see test | {exp} | {act} | {st} |")
    L += ["", "## Error Log", ""] + g(G_PROG, "## Error Log", keep) + ["| Timestamp | Error | Attempt | Resolution |", "|-----------|-------|---------|------------|"]
    for i, s in enumerate(t["sessions"][: s_idx + 1]):
        for e, f in s["errors"]:
            L.append(f"| {DATE} s{i + 1} | {e} | 1 | {f} |")
    L += ["", "## 5-Question Reboot Check", ""] + g(G_PROG, "## 5-Question Reboot Check", keep)
    L += ["| Question | Answer |", "|----------|--------|", f"| Where am I? | Phase {min(s_idx + 2, len(t['phases']))} |",
          f"| Where am I going? | {', '.join(t['phases'][s_idx + 1:]) or 'Done'} |", f"| What's the goal? | {t['done_when']} |",
          "| What have I learned? | See findings.md |", "| What have I done? | See above |"]
    if keep:
        L += ["", "---", "", "*Update this file after completing a phase, running validation, or encountering an error.*"]
    return "\n".join(L) + "\n"

# ---------------- chat cost model --------------------------------------------

def chat_input_tokens(fixed, extras):
    """fixed: tokens re-sent with every message (skill + project files).
    extras: dict turn->tokens added to the conversation at that turn (stays for later turns).
    Returns total input tokens over TURNS user messages, and the skill-attributable part."""
    total = 0
    attributable = 0
    conv = 0
    extra_cum = 0
    for turn in range(1, TURNS + 1):
        extra_cum += extras.get(turn, 0)
        total += fixed + conv + USER_TOK + extra_cum
        attributable += fixed + extra_cum
        conv += USER_TOK + REPLY_TOK
    return total, attributable


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


results = {"assumptions": {}, "tasks": {}}
CK_SKILL_TOK = tok(CK_BODY)
PWF_SKILL_TOK = tok(PWF_BODY)
results["skill_text"] = {"ck_body_tok": CK_SKILL_TOK, "pwf_body_tok": PWF_SKILL_TOK,
                         "ck_desc_tok": tok(CK_DESC), "pwf_desc_tok": tok(PWF_DESC),
                         "pwf_reference_md_tok": tok(open(os.path.join(os.path.dirname(PWF_SKILL), "reference.md"), encoding="utf-8").read())}

RESUME_PROMPT = "Continue this task. Read task_plan.md, progress.md and findings.md first, then carry on from the Next Step."

for tkey, t in TASKS.items():
    n = len(t["sessions"])
    R = {"chats": n, "ck": [], "pwf": [], "pwf_lean": []}
    # ---- context-keeper ----
    version = 1
    handovers_since_save = 0
    since_save = []
    proj_ctx = proj_hist = ""
    handover_in = ""
    for i in range(n):
        s = t["sessions"][i]
        files_in_project = tok(proj_ctx) + tok(proj_hist)
        fixed = CK_SKILL_TOK + files_in_project
        extras = {}
        # first message: pasted handover (or WELCOME questions on chat 1)
        if i == 0:
            extras[1] = 220  # WELCOME: 3 lines + up to 5 questions in the reply
        else:
            extras[1] = tok(handover_in) + 25  # pasted block + one-line status in reply
        for turn in range(1, TURNS + 1):
            extras[turn] = extras.get(turn, 0) + 12  # "Next:" line on every reply
        if s.get("paste"):
            extras[2] = extras.get(2, 0) - 0  # big paste guard: CK keeps sample out of project files (counted in files)
        # DONE: milestone?
        handovers_since_save += 1
        since_save.append(s)
        milestone = s["major"] or bool(s["files"]) or handovers_since_save >= 3 or i == 0
        wrote = 0
        if milestone:
            version += 1 if i > 0 else 0
            proj_ctx = ck_context(t, i, version, None)
            proj_hist = ck_history(t, i)
            wrote = tok(proj_ctx) + tok(proj_hist)
            handovers_since_save = 0
            since_save = []
        handover = ck_handover(t, i, version, since_save)
        extras[TURNS] = extras.get(TURNS, 0) + tok(handover) + wrote
        total, attr = chat_input_tokens(fixed, extras)
        base = '%s/ck/%s/after_chat%d' % (OUT, tkey, i + 1)
        write(base + "/PROJECT_CONTEXT.md", proj_ctx)
        write(base + "/PROJECT_HISTORY.md", proj_hist)
        write(base + "/handover.txt", handover)
        R["ck"].append(dict(chat=i + 1, fixed_per_msg=fixed, files_tok=files_in_project, ctx_tok=tok(proj_ctx), hist_tok=tok(proj_hist),
                            handover_tok=tok(handover), milestone=milestone, write_tok=wrote, total_input=total, skill_attr=attr,
                            output_extra=wrote + tok(handover) + 12 * TURNS))
        handover_in = handover
    # ---- planning-with-files (two variants) ----
    for variant, keep in (("pwf", True), ("pwf_lean", False)):
        plan = find = prog = ""
        for i in range(n):
            files_in_project = tok(plan) + tok(find) + tok(prog)
            fixed = PWF_SKILL_TOK + files_in_project
            extras = {1: tok(RESUME_PROMPT) if i else 0}
            new_plan, new_find, new_prog = pwf_plan(t, i, keep), pwf_findings(t, i, keep), pwf_progress(t, i, keep)
            if i == 0:
                # init from templates (sandbox), then fill: full creates of all 3
                extras[2] = tok(TPL_PLAN) + tok(TPL_FIND) + tok(TPL_PROG) + 60  # init-session output + files created
            # skill asks: refresh Next Step when phase changes, log findings while source is available,
            # update progress after a phase or test, validate the plan. Model: 4 edits of ~80 tokens + 1 validation run.
            for turn in (3, 5, 7, 9):
                extras[turn] = extras.get(turn, 0) + 80
            extras[4] = extras.get(4, 0) + 120  # check-complete --validate call + output
            # free plan: project knowledge is read-only, so all 3 changed files are re-created as downloads at the end
            wrote = tok(new_plan) + tok(new_find) + tok(new_prog)
            extras[TURNS] = extras.get(TURNS, 0) + wrote
            total, attr = chat_input_tokens(fixed, extras)
            plan, find, prog = new_plan, new_find, new_prog
            base = '%s/%s/%s/after_chat%d' % (OUT, variant, tkey, i + 1)
            write(base + "/task_plan.md", plan)
            write(base + "/findings.md", find)
            write(base + "/progress.md", prog)
            R[variant].append(dict(chat=i + 1, fixed_per_msg=fixed, files_tok=files_in_project, plan_tok=tok(plan), find_tok=tok(find), prog_tok=tok(prog),
                                   write_tok=wrote, total_input=total, skill_attr=attr, output_extra=wrote + 4 * 80))
    # native Claude Code hook injection for PWF (per user prompt): 50-line plan head + 20-line progress tail + framing
    ph = "\n".join(plan.splitlines()[:50]); pt = "\n".join(prog.splitlines()[-20:])
    R["pwf_claude_code_inject_per_prompt_tok"] = tok(ph) + tok(pt) + 60
    results["tasks"][tkey] = R

results["assumptions"] = dict(token_proxy="ceil(characters/4), same for both skills (tiktoken could not download its vocabulary here)",
                              turns_per_chat=TURNS, user_msg_tok=USER_TOK, reply_tok=REPLY_TOK,
                              project_files_in_context="claude.ai sends every Files-section file with every message",
                              pwf_on_claude_ai="no hooks and no lasting disk, so its 3 files must live in the Files section to survive between chats")
json.dump(results, open(os.path.join(OUT, "results.json"), "w"), indent=1)
print(json.dumps(results["skill_text"]))
for k, R in results["tasks"].items():
    print("\n==", k)
    for v in ("ck", "pwf", "pwf_lean"):
        print(v, [(r["chat"], r["fixed_per_msg"], r["skill_attr"], r["total_input"]) for r in R[v]])
    print("pwf CC inject/prompt", R["pwf_claude_code_inject_per_prompt_tok"])
