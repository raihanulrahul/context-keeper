import json, sys
R = json.load(open(sys.argv[1]))
out = []
P = out.append
st = R["skill_text"]
P(f"Skill text loaded into each chat: context-keeper {st['ck_body_tok']} tok, Planning with Files {st['pwf_body_tok']} tok (+{st['pwf_reference_md_tok']} if reference.md is opened)")
P(f"Always-on skill description: CK {st['ck_desc_tok']} tok, PWF {st['pwf_desc_tok']} tok")
P("")
P("| Task | Chats | Skill overhead per message, last chat (CK / PWF as shipped / PWF lean) | Skill-caused input tokens, whole task (CK / PWF / PWF lean) | All input tokens, whole task (CK / PWF / PWF lean) |")
P("|---|---|---|---|---|")
tot = {"ck": [0, 0], "pwf": [0, 0], "pwf_lean": [0, 0]}
for k, T in R["tasks"].items():
    row = []
    for v in ("ck", "pwf", "pwf_lean"):
        attr = sum(c["skill_attr"] for c in T[v]); total = sum(c["total_input"] for c in T[v])
        tot[v][0] += attr; tot[v][1] += total
        row.append((T[v][-1]["fixed_per_msg"], attr, total))
    P(f"| {k} | {T['chats']} | {row[0][0]:,} / {row[1][0]:,} / {row[2][0]:,} | {row[0][1]:,} / {row[1][1]:,} / {row[2][1]:,} | {row[0][2]:,} / {row[1][2]:,} / {row[2][2]:,} |")
P(f"| All three | 12 | | {tot['ck'][0]:,} / {tot['pwf'][0]:,} / {tot['pwf_lean'][0]:,} | {tot['ck'][1]:,} / {tot['pwf'][1]:,} / {tot['pwf_lean'][1]:,} |")
P("")
for v in ("pwf", "pwf_lean"):
    P(f"PWF ({v}) vs CK skill-caused tokens: {100*(tot[v][0]/tot['ck'][0]-1):+.0f}%; all input tokens: {100*(tot[v][1]/tot['ck'][1]-1):+.1f}%")
# project-file growth per chat (T1)
T = R["tasks"]["T1_web_tool"]
ckf = [c["files_tok"] for c in T["ck"]]; pwff = [c["files_tok"] for c in T["pwf"]]; pl = [c["files_tok"] for c in T["pwf_lean"]]
gck = (ckf[-1]-ckf[1])/(len(ckf)-2); gp = (pwff[-1]-pwff[1])/(len(pwff)-2); gl = (pl[-1]-pl[1])/(len(pl)-2)
P(f"T1 project-file tokens per message by chat: CK {ckf}, PWF {pwff}, PWF lean {pl}")
P(f"Growth per extra chat: CK +{gck:.0f}, PWF +{gp:.0f}, PWF lean +{gl:.0f} tokens per message")
for n in (20, 40):
    P(f"Projection at chat {n}: project files per message CK ~{ckf[-1]+gck*(n-5):,.0f}, PWF ~{pwff[-1]+gp*(n-5):,.0f}, PWF lean ~{pl[-1]+gl*(n-5):,.0f}")
P("")
P("PWF native (Claude Code with hooks) extra injected per user prompt at task end: " + ", ".join(f"{k} {v['pwf_claude_code_inject_per_prompt_tok']}" for k, v in R["tasks"].items()))
P("CK milestones (file save) per chat: " + "; ".join(f"{k}: " + "".join("M" if c["milestone"] else "-" for c in v["ck"]) for k, v in R["tasks"].items()))
print("\n".join(out))
open(sys.argv[2], "w").write("\n".join(out) + "\n")
