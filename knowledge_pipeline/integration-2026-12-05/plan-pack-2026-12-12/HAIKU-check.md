# Haiku fact check of plan-pack claims (read-only, 2026-12-12)

Source: /workspace/knowledge_pipeline/.ledger/ledger.jsonl (lookup by "id"). No hosted calls, no ledger write.

| # | Claim | Verdict | What the line says |
|---|---|---|---|
| 1 | L3675: reader answers ~0.64 of held-out, ~0.750 right | WRONG on accuracy | Held-out 372: "238 answered, precision 0.790", coverage 64%. The 0.750 is the confirm-only subset ("confirm 104 answered 0.750"). |
| 2 | L1209: 0.695 of 1,352 MN-DS at 0.822, two guesses | SUPPORTED | 700 setting: "answered share is 0.695 at accuracy 0.822"; 1352 distinct articles. |
| 3 | L2750: fresh2 used to choose wordings | SUPPORTED | "fresh2 not clean ... already used to choose lines/wordings." |
| 4 | L2956: ECB+ join F1 0.513 | SUPPORTED, qualified | Fixture (4 test topics) "F1 .5133"; full ECB+ test GBM "F1 .506". |
| 5 | L2885: resource tally 0.205 vs 0.206 (chance) | SUPPORTED | "25 hits = 20.5 pct"; "chance rate 20.6 pct" (bar 80 pct, FAIL). |
| 6 | L2475: split-half vs shuffled control already passed | SUPPORTED | "Jaccard 0.439 PASSES"; "shuffled control 0.0018 (under 0.02 HIT)". Line caveats halves not independent. |
| 7 | L3725: measured citation 0 of 98 | UNSURE | Line says "T215 0 of 98 answers trace". Number matches; the word "citation" does not appear. |
| 8 | L2881: discovery / residual clustering for new topics | SUPPORTED, qualified | evolve.py item H: "172 unplaced", "157 clusters", "0 candidates". Says "candidates", not "topics". |
| 9 | L3311: T181 step just waits, no new measurement | SUPPORTED | "WAITING on truth for heads with no public judge; ... proxy scores never meet this criterion." |
| 10 | L3227: proxy score must not be shown as a pass | SUPPORTED | "A proxy score may be shown only labelled proxy with its licence, never as a pass bar." |
| 11 | L2550: T154 does not need T153, or states its own dependency | SUPPORTED | "DEPENDS: T150 record (could start after T150)". Names its own dependency; T153 not mentioned. |
| 12 | L2743: owner yes dated 2026-11-19 for scoring MN-DS | WRONG | No owner yes in the line. Line is an agent SCORE note dated 2026-11-20; "owner call: gated vs ungated" is still open. "(scoring only)" does appear. |
| 13 | L4244: 3,741 never-used MN-DS; 11 of 17 topics reach 30 per half | SUPPORTED | "3,741 never used"; "only 11 of 17 topics reach 30 answered per half". Line says the count is not independently checked. |

## MERGED.md id check

Cited ids in /workspace/knowledge_pipeline/integration-2026-12-05/plan-pack-2026-12-12/MERGED.md (23): L1209 L2475 L2549 L2550 L2551 L2724 L2743 L2750 L2881 L2885 L2956 L3205 L3227 L3311 L3675 L3725 L3985 L4223 L4226 L4244 L4246 L4249 L4250.

All 23 exist in the ledger. Missing: none.
