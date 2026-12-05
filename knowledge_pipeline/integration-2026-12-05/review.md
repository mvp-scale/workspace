# Review of the D59 planning team (2026-12-05)

Reviewer `[O2]` (letter: Opus, from the system prompt; digit as assigned by the caller, not confirmed live). No agents launched, no ledger writes, no runs except read-only checks and the picker. Originals backed up in the session scratchpad before the edits.

Verdict: **go with fixes applied.** The planners' two designs were sound in shape, but they released 13 items that recorded rules hold back.

## 1. Overreach found and fixed (queue.yaml, both .md files)
| Item | Problem (evidence) | Now |
|---|---|---|
| T192, T193, T198 (I4, I5, I10a) | L3165: decision 3 "must be written before the run (L2446)". ledger-task-list.yaml I4/I5/I10a owner_needs also require decision 4 and a HOLD lift by name ('tool arm', 'condition heads'); L3190 repeats it for I10a. Planner B's "descriptive-only" and planner A's "sealed run" are both still runs. | `gate:decision-3` |
| I6fwd4 | I6 abandon rule (ledger-task-list.yaml:442): "drop that window ... do not rebuild it"; L3163 and L3190 apply it. L3140 is an earlier note, not a rule change. It would also write under demo/mockups/structure-live (the page tree). | `gate:abandon-rule` |
| B7 (I1b successor) | Same 329-row set as the FAILED T185 with one change, so it retries the round on the same data. The draft itself (lanes/int/prereg-I1b-successor.md) is "not filed" and leaves "is this worth a round at all" to the owner. | `gate:owner-words` |
| B4, B5, B6, S07c, S11p | CLAUDE.md: "12 steps, in order, as written"; act inside the current step. Current step is 3 (S-0003 open). No recorded decision lets steps 6-11 run first. F-0139 (step 8) already ran ahead of order. | `gate:method-order` |
| S04p, S05off, S08b | Choosing proxy truth, Clef as TPR/FPR reference, or the engine label rule over MV-of-3 (C-0009) answers ask 2 (truth); planner A marks that class C. Also out of method order. | `gate:truth+method-order` |
| T183 | Placement is a class-A fact (R-T183, L3148: F-0020); the close needs a takeover anyway. | gated after B8 |
Not overreach: B3, T181, B8, PRED, B1, I5prep (read-only, new folders, CPU). B2 is allowed (L3123 and L3161 route "filter generic anchors" to T195; the I6 ranges were predictions, not bars). It is now labelled a NEW measurement with one cut-off fixed before counting. Nothing in either file uses GPU, hosted calls, commits, restarts, deletes, or writes under data/. GPU conflict: both files apply the stricter reading (no GPU). Correct.

## 2. Consistency (one choice each)
- Provisional questions: now **none** in the queue. Each was a recorded rule (gated), the truth question (gated), or self-answerable (T183, TRIAGE, DEF set to ready or class A). Both files say so.
- Record format: planner A's `DECISION-LAYER` note wins. Planner B's `decision D..` lines are removed: D-ids are the owner's. `settled_by` = the note's L-id.
- Check roles: both use blind Haiku plus local MM3, combined by planner A's step 9 (per-question p only; goal and gate ignored).
- Budget: planner B's numbers win (6 Sonnet, 12 Haiku, 20 MM3, 600k helper tokens, 0 USD, 0 GPU a day). They are lower, and the owner watches tokens. Planner A's G4e now points to them.
- Planner A's T194 rebuild "B choice" became D. T180 became D until D58 scope is answered (matches queue KN). Added G6 (method order) as a D row.

## 3. Calibration (MM3-0893..0895)
- Recounted from run1-3.out against answer-key.md and answer-key-run3.md: 9/9, 9/9, 9/9 = **27/27**, 13 true and 14 false. sha256 of both keys matches the .sha256 files. Each key's file time is before its run (answer-key.md 09:02:07, runs at 09:02:44; run3 key 0.3 s before run3.yaml).
- Log: model clef-flash-q4km, baseURL 127.0.0.1:8018, budget line unchanged at $4.99. That points to local runs, but memory notes that the log's baseURL is unreliable.
- The count is honest; its reach is narrow. The questions were written by someone who knew the answers. Every question names a 48-74 line file or a single ledger line. Most are literal lookups, and T/F mostly alternate. The weight rule was set by the same planner.
- What the weight now allows: MM3 is one of two votes on class-A facts, using small pinned excerpts only (scope limit added). For B items it checks only the factual premises, not which option is better. It never decides alone. Planner A's rerun-with-blind-questions rule stands.

## 4. Loop
- Picker was right in order logic but had two defects, both fixed:
  - Check strings used $KP/$NEW/$NI/$LED, which nothing set, so every check would always fail. Added `next_item.py --check <id>` with those variables set. Ran it on all 16 wrap-up and first-batch items: the not-yet-run items FAIL as they should, and T185, T199, T186 PASS.
  - A parked dependency blocked ASKS and MPEND for good. Now parked counts as finished for ask and housekeeping items.
- Also fixed: DEF and HK wrote needs-you.md, which would have passed ASKS's check before ASKS ran. They now write defaults.md, and ASKS's check needs an `END OF ASKS` line.
- HK check is real: contract_check.py prints REFRESH THE HANDOFF (today 13.4 h stale).
- Inputs exist: data/step2/labels.jsonl; eng_c_oof_scores.jsonl; sealed 101/102 knowledge.json; runs-v7 chain.jsonl (3,604 lines); chain.jsonl inner 'id' and 'url' (B1 works); lanes/eng/truth_map.tsv; outside-truth-candidates.md; 15 waiting predictions.
- When the ready queue empties: HK, then ASKS, then MPEND, then stop. It does not idle; it ends. It restarts only on an owner answer via /go.

## 5. How far the main phase gets (plainly)
- After review: 12 main-phase items, about 3-4 h of CPU and agent time. Outcomes: a truth map and judges list for ask 2, five close packets, scored predictions, two small I6/I8 findings, one asks sheet.
- It does **not** move the CPU reader toward the CLAUDE.md goal. Every item that would (I4 tool arm, steps 4-11) waits on three owner answers: decision 3, method order (G6), truth (ask 2).
- Those three, plus the takeover ask, should lead needs-you.md. Together they release 16 queued items.

## 6. Remaining doubts
- G6 may be stricter than the owner intends: step-6/9/10 CPU analysis is harmless and was arguably implied by D58. It still needs one recorded line.
- PRED can never pass `0 waiting` if a check file is missing. The note-then-done path depends on the main session.
- B2's single cut-off is still a choice made by someone who has seen the 88/71 percent numbers.
