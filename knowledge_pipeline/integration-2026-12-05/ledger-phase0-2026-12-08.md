# Ledger merge, Phase 0 checks (no code), 2026-12-08

Snapshot: 3982 lines, last-line sha256 prefix 96e5cc74d64e. Read-only, one pass over ledger.jsonl (script in this session, rule below).

- Tasks that appear in the ledger: 225. Tasks with a PREDICTION note: 182.
- Prediction but NO score-like evidence (no note with SCORE, RESULT, MET, PASSED, FAILED, MISSED, measured or READING; no measure or verdict line; not dropped): **21**. A first, narrower rule (SCORE, SCORED or RESULT only) gave 54, so 33 of those have a score written in other words.
- The merge plan quoted 44 of 138 tasks; that was the plan's own count and used a different rule and population, so it is not compared here.

| Task | Title | Prediction line | Done |
|---|---|---|---|
| T48 | Owner decisions that unlock training of the BitMob mode | L1239 | yes |
| T49 | Build head_factory: head spec in, trained head out | L1242 | yes |
| T50 | Run the tools over every labelled text (pipeline piece  | L1258 | yes |
| T51 | Trainability survey: Pulse, Area, Understanding heads | L1265 | yes |
| T52 | Does picking unsure items beat random labels? | L1272 | yes |
| T53 | Stamp each head row with the Lean admit marker | L1279 | yes |
| T54 | Background learner: search and refit all heads on CPU | L1286 | yes |
| T57 | Train kinds and size heads on cached encoder vectors | L1307 | yes |
| T58 | Near-duplicate check: sealed set against training texts | L1316 | yes |
| T61 | Unsure-item queue from unlabelled CC-News | L1339 | yes |
| T62 | Triple support across publishers | L1345 | yes |
| T64 | Triples across dates, boilerplate learned | L1357 | yes |
| T65 | Do paraphrased facts match across articles | L1364 | yes |
| T66 | Syndicated copies vs independent reports | L1370 | yes |
| T67 | Entity extractor bake-off on Kaggle CPU | L1376 | yes |
| T70 | Size level head: dev repeat on 3 seeds | L1436 | yes |
| T71 | New encoder on human topic labels, paired with live hea | L1454 | yes |
| T83 | Paired interval for the T82 rerank gain (fresh2, CPU) | L1589 | yes |
| T84 | Area v1 candidate: head distilled from the IPTC term ma | L1595 | yes |
| T85 | Novelty v1: flag items outside the Area vocabulary | L1608 | yes |
| T87 | Condition: does more labelled data lift presence F1 | L1630 | yes |

Next (Phase 0, still no code): for each of these 21, read the prediction and the done line and write ONE appended score note or a correction (ledger lines are immutable). This needs a reader per task, about 21 small Haiku reads with MM3 receipts; not started.