# T284 register blind check (Haiku, 2026-12-12, read-only)

Scope: register.json and report.md in this folder. No ledger write, no commit, no model or mm3 run, no article text. Only this file was written.

## Ten sampled cells

| # | Cell | Register value | Checked against | Verdict |
|---|------|----------------|-----------------|---------|
| 1 | Set: ECB+ test (event grouping) | 206 docs, 10 topics, 20 sub-topics | L3020 text | SUPPORTED |
| 2 | Pkg T285 baseline: developments F1 at 11 groups / headline-only at 27 | 0.6357 / 0.7776 | L3020 text (frozen thr 0.04) | SUPPORTED |
| 3 | Pkg T287 baseline: p90 seconds per story | 5.591 s | MEASURES.md line 8 (pooled 815 stories, slow.jsonl) | SUPPORTED |
| 4 | Pkg T286 baseline: gold event mentions | 1780 mentions, 206 articles | L2953 text | SUPPORTED |
| 5 | Pkg T290 baseline: tuned-threshold developments F1 | 0.8537 | L3043 text (tuned thr 0.16) | SUPPORTED |
| 6 | Set: MN-DS DEV (T274), sha256 and size | fc27ac06...eae40, 1,084 | sha256sum dev.ids = fc27ac06...eae40; wc -l 1084; 1084 distinct | SUPPORTED |
| 7 | Set: MN-DS SEAL-A (T274), sha256 and size | 677b6847...b2bee (677b68470d2f5cca7fe81d036e6bfa2c2e6defce56a22deb2f183e93d23b2bee), 1,257 | sha256sum seal-a.ids matches; wc -l 1257; 1257 distinct | SUPPORTED |
| 8 | Set: MN-DS SEAL-B (T274), sha256 and size | 49914989...c1 (49914989a4f796a701e81fd8626563650c3b7d85c14f051fffe118c8b35b25c1), 1,328 | sha256sum seal-b.ids matches; wc -l 1328; 1328 distinct | SUPPORTED |
| 9 | Set: CheckThat 2025 T1 subjectivity (EN) | 2076 sentences | L810 text; wc -l of 4 TSVs = 831+463+485+301, minus 4 header rows = 2076 | SUPPORTED |
| 10 | Set: Wikipedia Current Events day-windows | 23 date files, 737 bullets | ls: 23 YYYY-MM-DD.json files; bullet count in the JSON files = 737 | SUPPORTED |

Total: 10 of 10 SUPPORTED. 0 WRONG, 0 UNSURE.

Sample coverage: 6 sets (ECB+ test, DEV, SEAL-A, SEAL-B, CheckThat, Current Events); 4 packages (T285, T286, T287, T290), each with a baseline number and a cited line or file.

## Checker runs (check_register.py, run from this folder with python3 -I -B)

| Command | Exit | Message |
|---------|------|---------|
| T285 | 0 | NOTE: declared spend 'ECB+ test (event grouping)' is spent (pass --spends to check it). OK: T285 row complete |
| T291 | 1 | REFUSE: T291: B5 discordant share d (assumed 0.20 is not measured) is NOT YET MEASURED (measured by T291); fill it in register.json first |
| T289 | 1 | REFUSE: T289: A4 store size bar (claims-based) is NOT YET MEASURED (measured by T288); fill it in register.json first |

Extra, not asked: T290 with --spends "ECB+ test (event grouping)" exits 1 (REFUSE, one-shot on a spent set, L3020/L3039/L3041/L3043). Matches report.md.

## Notes (not scored in the 10)

- The T291 refusal text says "assumed 0.20", while report.md describes d as unmeasured. The register value is the source of that message; the wording is worth a check.
- The T289 baseline conflict (145,184 B in CORRECTIONS vs 149,120 B in F1) is still open, as report.md states.
- The fact-join fixture count (1009 mentions) was not checked.
- Nothing calls check_register.py automatically (report.md says so).
