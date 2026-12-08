# Engine page plan (2026-12-08), for the owner's yes or no

Planner: current session [O?] (Opus; effort not set in ~/.claude/settings.json, so level unknown). Read-only except this file. No pipeline run, no hosted call, no viewer edit.
Words used: **step** = one of the 24 parts of the live chain in a window run (`/ops` `stages`). **Stage** = one of the seven contract stages (Read, Understand, Extract, Connect, Knowledge, World state, Decision). **Gate** = a contract check with a fixed bar (Q01 to Q49; the run-time ones are Q30 to Q49). **Outside truth** = a trusted public dataset labelled by people, not agreement with another model. **Last round** = the previous live window, runs-e2e-104 (43 items, 2026-12-07), against the latest, runs-e2e-105 (78 items, 2026-12-07).

## A. Bottom line
1. Engine becomes a **process page**: a four-tile momentum strip, then the seven stages in order as rows, each opening to its steps; every row shows "runs" and "proven" as two separate signals, plus its change since last round.
2. Unlike v3, it shows the definition of success (20 run-time gates, 8 pass), all 24 steps plus the stages with no step (Read, World state), and the evidence file behind every number. v3 showed only 6 old fields.
3. The honest headline the strip must carry: **the engine did not change between the last two rounds** (same code hash `cf5b8e74c8f56701` and the same model hashes in both run.json files). Every moved number is a change in the news, not in the engine.
4. One hook (Stage 2): "No answer yet traces back to its source text (0 of 98). See where the chain breaks."
5. The v3 look stays (common.css, tiles, one open fold). The old engine record stays whole, in one fold at the bottom.

| Tile (names what it counts) | Value today | Source |
|---|---|---|
| Run-time gates passing, all seven stages | 8 of 20 (0 of 7 stages pass all their gates; outside truth: 2 gates measured, 0 pass) | `/data` gates Q30 to Q49, `last.pass` |
| Chain steps that ran on the latest window | 17 of 24 (4 not attached, 3 deferred) | `/ops` stages, window 105 |
| Engine changes since last round (104 to 105) | 0 steps changed, 0 gate verdicts changed | `code_hash`, `model_sha` in both run.json; gate `history` |
| Next expected change | 2 owner asks: T224 (3 deferred steps would run), T225 (answers keep source pointers). 0 engine tasks in progress | `/data` tasks |

## B. Definition of success (from the record)
The contract's promise (`/data` `northStar.promise`): "Every answer shows its sources and whether it is proved, provisional or left open; every part ships with its measured result against outside truth, or the words never measured." Its measure: "Per stage: the run-time gates in quality.yaml, on public truth." So the engine succeeds when **every run-time gate Q30 to Q49 passes**. That includes the outside-truth gates: Q35 (truth_source `outside-gold:few-nerd-and-carb`), Q39 (`outside-gold:ecb-plus`), and Q32 and Q40, which are labelled `none-PROVISIONAL` but are meant to be scored on public truth (Q40 reads Wikipedia Current Events). It also needs every answer to resolve to source text (Q41, Q48, and the T215 chain walk).
On the page: the "Run-time gates passing" tile and each stage row's gate count show this directly. Today it is **unproven**: 8 of 20 pass, both measured outside-truth gates miss (Q35 F1 0.5957 against bar 0.6126, L3664; Q39 -0.1419 against +0.05, L3639), Q32 has 0 of 30 fields measured (L3595), and 0 of 98 answers trace to source (T215, L3659). Most readings were taken on window 104; no gate has been read on window 105.

## C. Page structure

### C1. Header and momentum strip (Stage 1, no click)
- Job sentence (one only): "This page answers: how the engine turns news into answers, step by step, whether each part works, and what moved since the last round."
- Shell line, the same as v3: health from `/ops` `health.verdict`.
- Four tiles, as in the table above. Each tile has a "measured against" line, like v3. Rules: the "runs" tile is never green, because a step that ran is not a step that is right (brief 1.5 question 3). The "changed" tile states the code hash fact and says output shares moved with the news.
- Under the strip, one line naming what is being worked on and what is anticipated: "In progress on the engine: nothing (6 tasks in progress are pages and records: B1, T220, T223, T227, T228, T230). Waiting on you: T224, T225. Held: T153 to T155 until one full migration works (L3699)."

### C2. The process line: seven stage rows, then steps (Stage 1, visible)
Each stage row shows its question (from `/data` `journey`), its steps that ran out of its total, its gates passing out of its total, an outside-truth chip (measured and passed, measured and missed, or never measured), and its change since last round. Gate tally by stage, from `/data` gates:

| Stage | Steps (draft map) ran / total | Gates pass / total (failing ids) |
|---|---|---|
| Read | 0 / 0 (no step) | 2 / 3 (Q43: adapter named 0 of 43) |
| Understand | 6 / 9 | 1 / 3 (Q32, Q33) |
| Extract | 7 / 8 | 1 / 3 (Q34, Q35) |
| Connect | 2 / 4 | 2 / 4 (Q37, Q38) |
| Knowledge | 1 / 2 | 1 / 2 (Q39) |
| World state | 0 / 0 (no step) | 0 / 2 (Q40, Q48) |
| Decision | 1 / 1 | 1 / 3 (Q41, Q42) |

Step-to-stage is the draft map `STEP_STAGE` (viewer.html:389, copied from opkp.py `MAP`, whose own comment says "a reading, to confirm"; the brief says 7 steps are doubtful). Every row that uses it carries a "draft map" chip.

### C3. Component table: one row per component (filled from files)
Columns: Stage, Component, Produces, Runs (window 105, of 78), Proven (outside truth?), Evidence, Change since last round (window 104, of 43; code unchanged in every row), Drill-in. Run shares come from `runs-e2e-10{4,5}/trace/run.json` `stages`. "Ran" includes partial output; empty and abstain are counted apart. Old field names are in brackets.

| Stage | Component | Produces | Runs 105 | Proven against outside truth | Evidence | Change 104 to 105 | Drill-in |
|---|---|---|---|---|---|---|---|
| Read | Source intake (no chain step) | source record, permission | NOT A STEP | not measured (validator gates only) | Q30 pass thin, Q31 pass thin, Q43 fail (L3566, L3594) | no baseline: one reading each | Q30, Q31, Q43 readings; T203 |
| Understand | windows: v6b reader [Macro/Pulse: story type, topic] | story type, topic, condition scores | working 78 | partial: MN-DS top-1 0.676, top-2 0.799 (human, build time, L2399) | /ops; model_sha v6b; L2399 | 43/43 to 78/78; p50 45.5 to 20.0 ms | per-answer bars, v6b card, training method |
| Understand | area_function [Area] | function reading | working 78 | not measured | /ops | 100% to 100% | outputs, map caveat (old Area is not this) |
| Understand | domain_rollup [Macro/Pulse domain] | 49 topics to IPTC top level (lookup) | working 78 | not applicable (lookup table) | specs/topic_to_iptc_v1.json | 100% to 100% | table, TOPIC_DISAGREE 49% to 41% |
| Understand | topic_landing [Topic] | landed IPTC topic node | partial 38, abstain 40 | partial: MN-DS confirm top-1 0.650 (L2758); publisher-section 0.372 is a proxy | /ops; L2758 | ran 63% to 49% | landing history, re-ranker round (loop_round.py) |
| Understand | condition [Condition present, which] | condition yes/no and kind | partial 70, abstain 8 | not measured (F1 0.66 is agreement with Sonnet, training.json) | /ops; training.json | ran 98% to 90% | per-kind heads, training row |
| Understand | place_student [Area: places] | region | partial 50, abstain 28 | not measured (Jev labels) | /ops; L2399 | ran 60% to 64% | PLACE_DISAGREE 5% to 8% |
| Understand | function_sentence | sentence function | not attached 78 | CheckThat AUC 0.791 against bar 0.85 (L2795) | not_attached_why | same | why not attached (669 ms) |
| Understand | time | date offset | not attached 78 | no model (judge AUC 0.607) | not_attached_why | same | proxy shown |
| Understand | factuality_story [Story type: fact or opinion] | factuality | not attached 78 | balanced accuracy 0.56 to 0.63 against 0.80, cross-validation only (L2795) | not_attached_why | same | why not attached |
| Extract | scan_dates | dates | working 78 | not measured | /ops | 100% to 100% | outputs |
| Extract | facts [Size: extraction] | amounts and dates as statements | working 78 | validator only: 3109 of 3109 resolve (Q34, L3596) | /ops; Q34 | 100% to 100% | BUNDLE_NO_SIZE 42% to 27% |
| Extract | independent_counter | cross-count of facts | working 77, empty 1 | not measured | /ops | 100% to 99% | INDEPENDENT_LOW 1 |
| Extract | tags_bundles [Direction cues] | change bundles | partial 30, empty 48 | not measured | /ops | ran 42% to 38% | CHANGE_NO_CONDITION 42% to 37% |
| Extract | span_rules | spans | partial 56, empty 22 | not measured | /ops | ran 81% to 72% | outputs |
| Extract | place_linker [Area: places] | country links | partial 62, empty 16 | validator only: 310 of 310 spans resolve (Q34) | /ops; Q34 | ran 93% to 79% | outputs |
| Extract | ner_fewnerd [Area: things] | typed names | working 78 | MISSED: Few-NERD F1 0.5957 against 0.6126 (Q35, L3664) | /ops; Q35 | 98% to 100% | score history, training row |
| Extract | claims_v1 [Understanding: claim, evidence] | claims | deferred 78 | not outside truth: relation F1 0.563 on an in-house scorer, not official CaRB (crosswalk 2) | /ops; v4 flags off | same | why deferred (T224) |
| Connect | journal_durable | story keys, repeats | working 78 | validator: Q36 pass, 2 readings (L3617) | /ops; Q36 | 100% to 100% | syndication counts |
| Connect | capability_list | capability candidates | partial 17, empty 61 | not measured | /ops | ran 28% to 22% | outputs |
| Connect | identity_g4 [Area: identity] | entity identity | deferred 78 | Q38 fail: IsA.add defect, 3329 of 4502 synthetic (L3638) | /ops; Q38 | same | defect, T224 |
| Connect | contradictions [Understanding: agree, contradict] | conflict edges | deferred 78 | not measured | /ops | same | why deferred (T224) |
| Knowledge | structure_pack [Understanding: consolidated] | placement on IPTC tree, developments | working 78 | MISSED: ECB+ developments F1 0.6357 against headline-only 0.7776 (Q39, 2 readings, L3639); Q34 382 span misses | /ops; Q34, Q39 | 100% to 100%; UNPLACED_HIGH 79% to 68% | Q39 history, span misses |
| Knowledge | novelty [Understanding: gap] | novelty | not attached 78 | no model (AUROC 0.51) | not_attached_why | same | proxy shown |
| World state | Resource state (no chain step) | state per resource | NOT A STEP | MISSED: event peak 0.2049 against chance 0.2056, bar 0.80 (Q40, read on runs-v7, not a window) | Q40, Q48 (L3618) | Q40: 2 readings, both fail | Q40, Q48 readings |
| Decision | decider: story_type | answer, provisional or abstain | 69 provisional, 9 abstain | not measured (Q32: 0 of 30 fields) | run.json `decider` | 86% to 88% answered | per-answer bars, reasons |
| Decision | decider: topic, topic_node | same | topic 53/25; node 38/40 | not measured | run.json `decider` | topic 79% to 68%; node 63% to 49% | same |
| Decision | decider: change [Direction] | change | not admitted 78 | not measured | run.json `decider` | not admitted both | why not admitted |
| Decision | decider: size [Size: answer] | stated size | not admitted 78 | Q25 old-engine agreement only, not outside truth | run.json; Q25 | not admitted both | old Q25 reading in fold |
| Decision | decider: traits [Traits, 51 questions] | none | not admitted 78 | none | run.json; drop register 4 | not admitted both | LOST: owner call |
| Decision | Answer to source chain | a source pointer per answer | 0 of 98 resolve | validator: Q41 33.3% reasons, Q42 5 of 10, Q49 pass | L3619, T215 L3659 | no baseline | the hook (D) |
| Build time | Consensus [Consensus, 4 voters] | label agreement | not a run step | Q04, Q16 never read | gates; drop register 3 | none | links to Training |

UNKNOWN or missing, with the reason: per-step correctness on window 105 (no gate is per step, so "Runs" is coverage only); memory and load time of the seven-stage chain (never measured; the Q28 tiles are from the old engine); a stage for World state and Read steps (no chain step exists); whether the v6b file scored at L2399 is the same file as the live sha `02fcf5c0` (not checked); per-step baselines older than window 104 (windows 1 to 6 and 101 to 102 exist in `/ops` history only as window totals; their run.json files were not compared step by step here).

### C4. Drill-in (one fold open at a time, `details name="engine"`)
Opening a stage shows its steps (rows above). Opening a step shows its outcome counts (ran, empty, abstain, not attached, deferred) for 105 next to 104, median and p90 ms, the gap codes it triggers (run.json `gaps`, for example LANDING_WEAK 37% to 51%), its gates with their history, its outside-truth score with source line and date, why it is not attached (run.json `not_attached_why`), and a link to its Training row (data source, teacher, adopt rule; crosswalk section 2). For decider fields: per-answer bars (provisional, abstain, not admitted) and the share with a reason text. No article text is read: counts only.

### C5. Where the old Engine record lives
At the bottom, one quiet fold: "Older consumer, reference only: first engine card, 2026-11-12 (12 fields, 41 changes, 6 tried groups)", rendered exactly as `engineView` renders it today (E2 to E25, brief 1.3). Its last field readings are v6b-student on 2026-11-04 (L773), as agreement with Sonnet, not accuracy.

## D. Focus and invite
- **Stage 1, FOCUS** (no click): the job sentence, four tiles, the work line, and the seven stage rows. Read top to bottom, it explains how the engine works end to end (Read to Decision), and whether the whole process works (8 of 20 gates; 0 of 7 stages complete; engine unchanged since last round).
- **Stage 2, INVITE** (one hook): "No answer yet traces back to its source text (0 of 98). See where the chain breaks." It opens the T215 chain walk: answer, then edge, then evidence, then span, then source bytes, with the first broken link (the decider keeps no pointer) and the owner ask T225 that would fix it. Reason: it is the first link the promise in B depends on, and it is one owner yes away from moving.

## E. Nothing lost (old Engine tab, by drop register and brief 1.1)
| Old thing | New place |
|---|---|
| E1 banner | Removed; the fold title says "reference only" |
| E2 to E6, E10, E12 to E22, E24, E25 (card, ready line, field strip, plain words, layer tables, consensus, fit, checks, assumptions, notes, next decision, 41 changes, how it works, tried instead) | Old-record fold, unchanged |
| E7 to E9, E11 speed and memory tiles | Old-record fold; the front shows live per-step medians in the drill-in, and memory is marked "not measured on the seven-stage chain" |
| E23 glossary | Shared glossary (brief section 0); old-only terms stay in the fold |
| Story type, topic, condition, direction, size, Macro/Pulse, Area, Understanding (crosswalk) | Component rows, old name in brackets |
| Ready verdict (80% agreement bar) | Old fold; the front uses ANSWER, PROVISIONAL or ABSTAIN per decider field |
| Consensus (4 voters), fit tests | Build-time row, linked to Training; Q04 and Q16 shown as never read |
| Traits (51 questions) | Decider traits row, marked LOST: needs an owner call (drop register 4) |
| Reach (share of real cases found) | Old fold; condition row drill-in cites condition_reach 0.293 (Q25, L773) |
| v3 six-field crosswalk table | Merged into the component table (a better replacement) |

## F. Risks, and a check that would prove the plan wrong
- **The draft stage map is wrong for some steps.** The stage rows would then miscount. Mitigation: "draft map" chip; owner question G2.
- **Windows of 43 and 78 items, and different news.** Moves of 5 to 15 points in run share (place_linker 93% to 79%, topic 79% to 68%) are within what news mix explains; with the code unchanged, none is an engine change. The page must say "news changed, engine did not", or it implies momentum that does not exist. A true baseline is the same items replayed on both versions, and no such replay exists for 104 against 105.
- **Mixed windows.** Gate readings are on 104 or older (Q40 on runs-v7), step counts on 105. Every number names its window.
- **Build-time scores look like live scores.** MN-DS, CheckThat and Few-NERD scores come from build-time test sets on set dates. The "Proven" column shows the date and source line, and never colours a step green on a build-time score alone.
- **Overlap with other pages.** Story (stage summary), Quality (gate detail) and World news (speed) share facts. Engine shows gate counts and links to Quality for the text; Story keeps the stage summary. If the owner reads them as repeats, the plan fails the no-repeat rule.
- **Crosswalk unsure claims.** 14 of its 59 claims were unsure (crosswalk 4). Rows that use them (place_student, capability_list, domain_rollup) carry source lines only.
- **Check that proves it wrong:** a blind Haiku, given only the mock and the files named in C3, re-derives every number. Any mismatch fails the mock. Second check: shown the mock, the owner cannot answer within a minute "does the whole process work, what changed since last round, what is next". If so, the structure is wrong.

## G. Questions for the owner (yes or no)
1. Is this correct: Engine is a process page (four-tile strip, seven stage rows, steps on click), and v3's three numbers are replaced?
2. Is this correct: until a reviewed step-to-stage map exists, Engine may use the draft map with a "draft map" chip?
3. Is this correct: "last round" means the previous live window (104 against 105), and the page should say "engine unchanged" when the code hash matches, rather than show output moves as momentum?
4. Is this correct: each row shows "runs" and "proven" separately, and "runs" is never green?
5. Is this correct: the one hook is the answer-to-source chain (0 of 98, T225)?
6. Is this correct: gate counts appear on Engine but gate text stays on Quality (one source, no repeated text)?
7. Is this correct: traits (51 questions) stays a visible LOST row until you decide its home?

## H. Build order
1. Static mock `/workspace/demo/mockups/viewer-redesign/v4/engine.html` on `v3/common.css`; numbers typed from the files in C3, each with its source in a hover; one Sonnet builder [S2]. A prediction and pass line go in the ledger first.
2. Render at 1300 px and 390 px and look; a blind Haiku number check [H1] (F, first check); MM3 local on the plan questions; record which reviewer ran.
3. Owner look and yes or no on G1 to G7.
4. Only after a yes: extend cp.mjs `/ops` to serve per-step states and `code_hash` for the previous window next to the latest (today `/ops` serves per-step states for the latest window only). Then replace `engineView` in viewer.html: the front from `/ops` and `/data`, and the old card moved whole into the fold. Undo is `git checkout viewer.html`. A viewer restart on :18766 needs the owner yes.
5. Verify the served page against `/data` and `/ops`; record the readings; no commit unless the owner asks.
