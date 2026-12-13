Skill text loaded into each chat: context-keeper 2598 tok, Planning with Files 2209 tok (+5538 if reference.md is opened)
Always-on skill description: CK 55 tok, PWF 152 tok

| Task | Chats | Skill overhead per message, last chat (CK / PWF as shipped / PWF lean) | Skill-caused input tokens, whole task (CK / PWF / PWF lean) | All input tokens, whole task (CK / PWF / PWF lean) |
|---|---|---|---|---|
| T1_web_tool | 5 | 3,244 / 4,307 / 3,670 | 162,946 / 216,553 / 187,888 | 280,696 / 334,303 / 305,638 |
| T2_report_deck | 3 | 3,090 / 3,809 / 3,172 | 94,451 / 120,735 / 106,084 | 165,101 / 191,385 / 176,734 |
| T3_data_analysis | 4 | 3,191 / 4,035 / 3,398 | 128,896 / 167,296 / 145,626 | 223,096 / 261,496 / 239,826 |
| All three | 12 | | 386,293 / 504,584 / 439,598 | 668,893 / 787,184 / 722,198 |

PWF (pwf) vs CK skill-caused tokens: +31%; all input tokens: +17.7%
PWF (pwf_lean) vs CK skill-caused tokens: +14%; all input tokens: +8.0%
T1 project-file tokens per message by chat: CK [0, 409, 489, 573, 646], PWF [0, 1454, 1679, 1902, 2098], PWF lean [0, 817, 1043, 1264, 1461]
Growth per extra chat: CK +79, PWF +215, PWF lean +215 tokens per message
Projection at chat 20: project files per message CK ~1,831, PWF ~5,318, PWF lean ~4,681
Projection at chat 40: project files per message CK ~3,411, PWF ~9,611, PWF lean ~8,974

PWF native (Claude Code with hooks) extra injected per user prompt at task end: T1_web_tool 559, T2_report_deck 552, T3_data_analysis 480
CK milestones (file save) per chat: T1_web_tool: MMMMM; T2_report_deck: MMM; T3_data_analysis: MMMM
