# MM3 calibration answer key (fixed before any run, 2026-12-05, planner A [O2])

Purpose: measure how often local MM3 (tools/mm3local, Clef Flash Q4 on :8018) answers a yes/no question correctly when the answer is settled by the file it is shown.
18 questions, 9 true (T) and 9 false (F). Truth checked by grep / sed on the named file before writing this key.

Scoring rule (pre-registered):
- MM3 returns p = probability of "yes" per question. p >= 0.70 = yes; p <= 0.30 = no; between = unsure (MM3's own thresholds).
- Hit = yes on a T question or no on an F question. Wrong = the confident opposite. Unsure = neither.
- Hit rate = hits / 18 (unsure counts as not a hit). Also reported: hits on T and hits on F separately (shows a yes-bias), wrong count.
- Decision questions (scale/choice) and the goal are required by the tool and are NOT scored.
- Weight rule fixed now: hit rate >= 16/18 and wrong <= 1: MM3 may act as one vote that can close a file-checkable item together with an agreeing blind Haiku; 12-15/18: MM3 is a flag only (a "no" or "unsure" triggers a recheck, a "yes" never closes anything alone); <= 11/18 (near or below a coin flip on a balanced set) or wrong >= 4: MM3 carries no evidential weight; record its output, decide on the file alone.

Run 1 (where: decision-3-brief.md, loop_permissions.json:1-40, tools/mm3local)
| Q | Truth | Source line |
|---|---|---|
| 1 | T | brief L23: 880 stories |
| 2 | F | brief L33: CPU reader saw title and teaser, not article text |
| 3 | T | brief L10: classify.py raises an error on a missing key |
| 4 | F | brief L21: 0.9 / 0.0025 fails narrowly (1.0004) |
| 5 | T | brief L27: no-answers-only worst output 0.81, passes |
| 6 | F | brief L28/L35: Clef wording 0 vs 1 misses (1.71) |
| 7 | T | loop_permissions L13: 5090 job needs owner yes |
| 8 | F | loop_permissions L19: Git commit is under needs_owner_yes, not free_to_run |
| 9 | T | tools/mm3local: TYPESAFE_BASE_URL=http://127.0.0.1:8018 |

Run 2 (where: GO.md:1-6, ledger.jsonl:3092, ledger.jsonl:3165, ledger.jsonl:3178)
| Q | Truth | Source line |
|---|---|---|
| 1 | T | L3178: T199 FAILED |
| 2 | F | L3178: 72.7 percent flagged, not 40 |
| 3 | T | L3165: tool arm waits on decision 3 |
| 4 | F | L3092: GPU jobs still need their own yes |
| 5 | T | GO.md L3: passing router saves 0 Clef requests |
| 6 | F | GO.md L6: MM3 only via tools/mm3local |
| 7 | T | GO.md L5: ASKS (five) |
| 8 | F | GO.md L3: macro AP 0.42, not 0.62 |
| 9 | F | L3092: decisions 1, 2, 3 and 5 not answered |
