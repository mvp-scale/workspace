# HAIKU blind sample: 15 claims from MEASURES.md checked against F1 to F8 (2026-12-12)

Read-only. CPU only (`python3 -I -B`). No ledger write, no commit, no model run, no mm3 call. Counts and ids only; no article text.

| # | Crew | Claim (as cited) | Re-check and result | Verdict |
|---|---|---|---|---|
| 1 | F1 | claims_v1 deferred on all 904 articles in w102 | trace/a/*.json: 904 files, claims_v1 key on 904, deferred_to set on 904 | SUPPORTED |
| 2 | F8 | ledger L3020 holds 0.8537 at thr 0.16 | ledger line 3020 contains "0.8537" and "0.16" | SUPPORTED |
| 3 | F2 | pooled 815 stories: median 2.802 s, p90 5.591 s | slow.jsonl of e2e-107 and e2e-102 pooled: 815, median 2.802, p90 5.591 | SUPPORTED |
| 4 | F3 | 102 story keys with 2 or more publishers (7 days) | queue.sqlite read-only, same filter as f3_count.py: 102 | SUPPORTED |
| 5 | F3 | those 102 keys cover 207 stories | same query: 207 | SUPPORTED |
| 6 | F7 | ECB+ has no source or publisher field | docs: 780 docs, keys id, split, topic, sub, ents, title, sentences; text search for publisher, domain, source_name, http, "url" in both files: all 0 | SUPPORTED |
| 7 | F4 | scikit-learn 1.9.1 in the venv | venv python: 1.9.1 | SUPPORTED |
| 8 | F4 | passing affinity= raises TypeError; metric= works | venv test: TypeError (unexpected keyword 'affinity'); metric='precomputed' gives labels [0,0,1] | SUPPORTED |
| 9 | F4 | SQLite 3.45.1 with FTS5 | venv and system python: 3.45.1, FTS5 table creates | SUPPORTED |
| 10 | F4 | developments_v0.py imports no sklearn | import lines: os, re, sys, json, math, hashlib, collections, datetime, plus local modules; "sklearn" count 0 | SUPPORTED |
| 11 | F5 | ECB+ slot questions: who 407, where 141, when 175 | join.json mentions 1009; events with a non-empty slot: 407 / 141 / 175 | SUPPORTED |
| 12 | F5 | 87 ECB+ events span 2 or more docs (of 457) | events 457; in 2+ docs 87; single-doc 370 | SUPPORTED |
| 13 | F5 | who single-doc 328, multi-doc 79 | slot-level rule (docs of the slot's own mentions): 328 / 79; where 81 / 60; when 114 / 61. The all-mention rule gives 323 / 84, so F5's split uses the slot-level rule | SUPPORTED (slot-level definition) |
| 14 | F6 | same story on 2+ days: rule A2 39, rule A 31, rule B 37 | f6.py: A 31, A2 39, B 37 (23 date files, 737 bullets) | SUPPORTED |
| 15 | F6 | longest consecutive run of a same-story key is 6 days | f6.py: longest run 6 for A, A2 and B | SUPPORTED |

## Totals
- Supported: 15
- Wrong: 0
- Unsure: 0

## Notes (not counted against the 15)
- F1 raw bytes re-check: title 62,697 and body 2,117,846 (w102), title 3,936 and body 145,184 (w107), both match. The body is the top-level `text` field. A first attempt read `article_line.text` and gave 0; that was my error, not the crew's.
- F3 live drift: the queue is live. Re-running f3_count.py now gives 15,763 window rows, 15,640 distinct keys, and 1-publisher keys 15,538. MEASURES.md (15,786 / 15,663 / 15,561) was an earlier run, 23 rows higher. The 102 and 207 figures are unchanged. MEASURES should note the run time.
- F5 all-mention split (323 / 84 for who) differs from the slot-level split. Not an error in F5, but MEASURES should say which definition it uses.
- F2 under-2400 s counts (856 at median, 429 at p90) recomputed by arithmetic from the same figures: SUPPORTED.
- F6 current-events basis: 23 files, 737 bullets, consistent with F6.
