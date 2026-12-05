# Run 3 answer key (written after runs 1-2 scored 18/18, before run 3 was sent)

Why: runs 1-2 were single-line lookups. Run 3 asks one-step inferences (compare two numbers, count rows, check a value against a bar) on the same kind of files. Same scoring rule as answer-key.md. 4 T, 5 F.
Where: decision-3-brief.md, ledger.jsonl:3084 (T199 task, acceptance "at most 40%"), ledger.jsonl:3178 (T199 block, 72.7 percent).

| Q | Truth | Why |
|---|---|---|
| 1 | F | brief table: only one of four readers passes |
| 2 | F | router answering 65.1% does not pass |
| 3 | F | the reader answering all questions has the fewest outputs inside (13.3%) |
| 4 | T | 39.1 < 65.1 |
| 5 | T | 72.7 percent flagged > at most 40% |
| 6 | T | interval 44.3 to 95.9 excludes 100 |
| 7 | F | brief: "I have not measured the time saved" |
| 8 | T | 1.0004 > 1, fails |
| 9 | F | close neighbour 1.003 "just fails" |

Weight rule unchanged from answer-key.md, applied to all 27.
