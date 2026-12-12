# T284 register (2026-12-12). No ledger write, no scoring, no article text, CPU only.

## Run
- `cd /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t284-register`
- `python3 -I -B check_register.py T285`
- `python3 -I -B check_register.py T290 --spends "ECB+ test (event grouping)"`
- Files: register.json (17 sets, 9 packages), check_register.py (stdlib only).

## Results (exit codes)
| Command | Exit | Reason |
|---|---|---|
| T285 | 0 | row complete; ECB+ test spent, NOTE only (repeat, not one-shot) |
| T286 | 0 | row complete |
| T290 | 0 | row complete (no --spends, NOTE lists the worn set) |
| T290 --spends "ECB+ test (event grouping)" | 1 | one-shot and set spent (L3020, L3039, L3041, L3043) |
| T291 | 1 | discordant share d NOT YET MEASURED (T291 step 1) |
| T289 | 1 | A4 size bar NOT YET MEASURED (T288) |
| T292 --spends "Wikipedia Current Events day-windows" | 0 | unspent |
| T299 | 1 | no row |

## Package rows
| Id | Judge | Metric | n | Baseline (number, source) | Bar | Spends | One-shot |
|---|---|---|---|---|---|---|---|
| T285 | code, check-developments-ecb.py | F1 at 11 and 27 groups | 206 | 0.6357 / 0.7776, L3020 | within 0.005 | ECB+ test | no |
| T286 | code, file check | docs with tool mentions file | 206 | 1780 gold mentions, L2953/F8 | 206 of 206 | none | no |
| T287 | code, wall clock | s/story p90, window time, multi-publisher keys | 300 | 5.591 s p90, MEASURES A1 | under 2400 s, at least 20 keys | A1 pool | no |
| T288 | code, claims_v1 | claims, quote bytes | 54 | 0 claims, MEASURES A4 | 54 of 54, numbers printed | window 107 | no |
| T289 | code, hash and literal check | hash equal, quotes, bytes ratio | 54 | 145,184 B raw | replay equal, 0 failed quotes, bytes at most T288 bar | w107, DEV | no |
| T290 | code, same script | F1 dev then test | 206 | 0.8537, L3020/L3043 | dev above 0.7776, test at least 0.8537 | ECB+ test | yes |
| T291 | code, rule questions | retention vs lead-sentence rival | 723 | 723 questions, F5 | 2 SE, margin above 0.05 / 0.12 | slot questions | yes |
| T292 | code, shuffled control | actor-link share | 39 | 0.8333 (5 of 6), SE 0.060 | 2 SE over shuffle, margin at least 0.12 | Current Events | yes |
| T293 | code, literal check | answer differences | 54 | 1.0 retained today | 0 differences, 0 failed quotes | none | no |

NOT YET MEASURED (never a number in the register): A4 size bar, measured by T288 (blocking for T289); B5 d, measured by T291 step 1 (blocking); A2 replay hash baseline, measured by T289 step 1 (not blocking, T289 step 1 checks it).

## READ (opened this run)
- Ledger lines, each confirmed with grep -n '"id":"Lxxxx"': L737 L744 L747 L810 L811 L812 L1176 L1209 L1215 L1456 L1557 L2753 L2754 L2953 L2956 L3020 L3039 L3041 L3043 L3049 L3675 L4257 L4261 L4277 L4288 L4289 L4290 L4294 L4296 L4301; task lines L4297 L4298 L4308 to L4314 (steps, acceptance).
- Text opened: L3020, L3043, L811, L812, L4277 (DEV, SEAL-A, SEAL-B sha256, full), L4290, L4296.
- MEASURES.md (A1 5.591 s, A4, B5, C1 numbers), frontrun/F8.md (set rows), frontrun/F6.md (31/37/39), MERGED-PATH.md CORRECTIONS (w107 145,184 B), newsreader/nr/serve.py:14 (NR_KEEP_DAYS 7).

## INFERRED
- Status words: DEV "unspent" (F8 says open for ablation); window 107/102 and the pilot pool "unspent" (no scoring found); pull-out questions as their own set built from ECB+ test mentions.
- T286 baseline uses 1780 gold mentions as the reference count; the tool-made count does not exist yet.
- T288 baseline 0 claims; T289/T293 n=54 and baselines; one-shot flags (card text says one labelled run only for T290; T291 and T292 set one-shot by my reading of "pre-registered, small n").
- Blocking rule: d and the size bar must be filled before the check passes; the A2 hash baseline is not blocking.
- 5 of 6 baseline for T292: taken from MEASURES.md C1 text, origin not traced.

## Tension and not found
- T290 is one-shot on a spent set: the check passes without --spends and refuses with it. Owner call needed on whether a labelled repeat is allowed (L3043 wording); I added no override.
- Not found: "CheckThat 300" (ledger 2076; step 2 1499); "T28 sets" beyond gold_T28.json; w107 byte count differs (145,184 per CORRECTIONS and card, 149,120 per F1 title+body); overlap recompute of DEV/SEAL ids vs scored-run id files was NOT redone (L4277 says 0).
- The register does not yet stop a card by itself: nothing calls check_register.py automatically.
