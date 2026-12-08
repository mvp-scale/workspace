# Blind fact check, 2026-12-08 (read-only)

Checker: [H?] (Haiku letter from the session; digit inherited, level unknown). No edits, no hosted calls.

| # | Claim (short) | Verdict | Evidence (exact words or output) |
|---|---|---|---|
| 1 | L2542 is T154 task line; needs lists T153 | CONFIRMED | L2542 `"task":"T154"` ... `"needs":["T153"]` |
| 2 | L2541 is T153 task; note L2549 says T153 DEPENDS on T152 gate | CONFIRMED | L2541 `"task":"T153"`, `"needs":["T152"]`. L2549: "DEPENDS: T152 gate (equal-coverage comparison)" |
| 3 | L3306: 3 of 3 wait on T152, no truth supports 0.90 bar | CONFIRMED | L3306: "3 of 3 wait: no truth in the Domain labels supports the 0.90 bar." |
| 4 | Domain agreed only 0.424 on MN-DS vs 0.90 bar (L3308 or near, grep 0.424) | CONFIRMED | L3308: "the head agrees with human labels on 0.424 (L2724); your bar is 0.90". Source L2724: "top-1 Domain via primary map vs human 0.424" (MN-DS fresh2) |
| 5 | L3699 contains 'I'd hold off until we can get one completed transformation' and 'We gotta make sure the migration works' | WRONG (wording) | L3699 says: "I'd hold off until we can get one uh completed transformage. We gotta make sure the migration works." The first quote differs: "uh" is inserted and "transformage" (not "transformation"). Second quote is verbatim. Substance matches. |
| 6 | L2550 says the journal is 'not built' | CONFIRMED | L2550: "the journal (not built)" |
| 7 | runs-e2e-107/trace/ has chain.jsonl, slow.jsonl, slow_consolidate/consolidated.json | CONFIRMED | `ls trace/`: chain.jsonl, slow.jsonl, slow_consolidate/ ; `ls slow_consolidate/`: consolidated.json (also educate_index.json, evolved.json, knowledge.json, etc.) |
| 8 | SCORE note on T224 (grep 'attempt 2, window runs-e2e-107'): ratchet regression 0.9306 to 0.9296 | CONFIRMED | Line 3971 starts "SCORE (a note, not a verdict), attempt 2, window runs-e2e-107". Text: "knowledge, 'Who-did-it correctness (auto answers)', value was 0.9306 now 0.9296 (a drop of 0.001". |
| 9 | Plan says phases 0 and 2 run now without owner approval; changing cp.mjs and engine.mjs needs owner yes | WRONG (second half) | Plan line 101: "Order: phases 0 and 2 can run now." Phase 0 row: owner-only "No". Phase 2 row: owner-only "No". Line 119: "we may change cp.mjs and engine.mjs on a branch ... but releasing v2.1 and committing need your yes first?" Phase 1 row: "Code edits on a branch are not owner-only." So the owner yes is for contract release and commit, not for editing cp.mjs/engine.mjs. The "without owner approval" wording is not stated verbatim in the plan. |

Counts: CONFIRMED 7 (claims 1, 2, 3, 4, 6, 7, 8); WRONG 2 (claims 5, 9); UNSURE 0.
