# Triage of old open engine tasks [S2], 2026-12-05 (readings only; no ledger write, no state change)

L = line number in ledger/ledger.jsonl. All eight show "unproven open".

| Task | Reading | Supporting last line |
|---|---|---|
| T-0007 Clef throughput tuning | close (as recorded) | L532 F-0040: "llama.cpp flags do not move Clef; speed needs fewer tokens or a different serving engine"; R-0052 scored wrong (L530) |
| T-0008 NVFP4 on vLLM | close (as recorded) | L585 outcome R-0057 (last under the task); R-0053..R-0057 all scored; R-0054 wrong: 15/20 readings identical vs 90% target |
| T-0009 Clef two-step screen | keep | L1442 outcome R-0230 (2026-12-05): full-text no_only worst ratio 0.156, answered share 0.082; L1445 F-0138: passes come mostly from answering fewer questions. Own screen bars R-0058..R-0061 were scored right |
| T-0011 Definition validation, pilot50 | park | L612 predict R-0068 is the last line; R-0064..R-0068 never scored, and data/jury/pilot50 holds no juror v2 files (only country-script-v2) |
| T-0013 Acceptance criteria draft | close (superseded) | L1140 D-0038: "contract = parent of all criteria"; also L772 D-0018 scorecard rule. R-0077/R-0078 scored wrong. Draft decisions 2-4 were left open in the task text |
| T-0014 Extract-then-map on topic | close (as recorded) | L667 outcome R-0084: 39/42; L668 F-0051: phrase mapping by Jev equals direct choice, e5 mapping 21/42 |
| T-0025 Model suite | close once R-0140 is settled | L1453 outcome R-0124 (2026-12-05): full-run mean AP 0.8408 vs pilot 0.8384; R-0140 is the one still waiting (proposed unscorable, pred-proposals.tsv) |
| T-0026 Kaggle login gap | park | L1211 edit: items 2 and 3 marked DONE; item 1 needs the user's API token; I found no line recording items 4 and 5 as done (Trainer page grep for "Kaggle login": no hit) |

Close and park above are proposals; whoever holds the ledger writes them.
