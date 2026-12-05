# Voter B [S2], lens: measurement and truth. 2026-12-05
`L####` = knowledge_pipeline/.ledger/ledger.jsonl (read with `sed -n '####p'`). `ledger` = `node tools/ledger.mjs show <id>`. All picks PROVISIONAL.

## Q1. CLASS: DECIDE (unit, bar, filling); GATE (engine change). BLOCKER: no recorded "worth using" rule; only Step 1 tolerance is on record.
a) 180 engine outputs, D-0004 worst ratio <= 1; unanswered keys filled from Clef; saving reported, no bar.
b) daily rates with per-key TPR .95 / FPR .0025. c) per-story share inside d, with a new share bar (derived after results: not allowed).
PICK: a. Judge I4 against D-0004 as recorded, one primary setting named before the run (fq .001/mq .05, the failing router, not the picked-after no_only); all other settings, an all-CPU zero-fill arm, requests removed and text seen are descriptive; a pass reads "inside Step 1 tolerance on the reused 880", never "worth using" or accuracy.
EVIDENCE: ledger D-0004, F-0020, F-0134, F-0138; L2446, L2457, L2566, L3165. UNBLOCKS: T192, then T193, T198 (needs a new copied script; HOLD lift rests on the D58 reading).
UNDO: supersede the decision note; re-score saved per-story answers. WRONG IF: the I4 card names a bar or primary setting not already in D-0004/L2455, or the owner's unit differs.

## Q2. CLASS: DECIDE. BLOCKER: 0 of 16 priority keys have exact public truth (6 proxy, 10 none).
a) three tiers: "accuracy" only on an open set whose question and text match; "proxy signal" otherwise related; "agreement with <model>" else.
b) count the 6 proxies as truth. c) a model jury as truth.
PICK: a. Proxies are reported beside agreement, never pass or close a bar; step 3 and its alpha >= 0.667 bar stay open and unlowered.
EVIDENCE: b3-truthmap/truth_map_v2.tsv, notes.md; t181-judges/judges.tsv; L3205; ledger S-0003. UNBLOCKS: none by itself (S04p, S05off also wait on Q3).
UNDO: relabel result lines. WRONG IF: any report calls a proxy or model-agreement number accuracy.

## Q3. CLASS: GATE (it changes the owner's "12 steps, in order, as written"). BLOCKER: step 3 cannot finish without raters.
a) no later method step runs; do only step-3 work. b) steps 6-11 on CPU labelled "AGREEMENT-ONLY, out of order, closes no step". c) rewrite step 3 to proxies.
PICK: a. Hold B4-B6, S07c, S08b, S11p; put b to the owner with the note that thresholds fitted on Clef agreement cannot later be quoted as validated.
EVIDENCE: /workspace/CLAUDE.md "How work is done"; queue.yaml gate:method-order; review.md section 1 (F-0139 already ran ahead). UNBLOCKS: none.
UNDO: nothing run. WRONG IF: a recorded owner decision allowing out-of-order steps is found.

## Q4a. CLASS: DECIDE. BLOCKER: T183-T185, T194, T200 held by S?; D46 refuses `done` from another label.
a) take over by the kit's own route under own label, close as recorded; T194 stays partial. b) notes only, leave all held. c) write as S? (forgery, excluded).
PICK: a. AGENTS.md:30 lets another agent `start` a blocked task: start T183; for in-progress T184/T185/T200 first `block` with the true reason ("holder session ended; takeover under D60 consensus"), never "owner's words"; verdicts by a different agent: T183, T185, T200 FAIL, T184 pass only after a blind recount of all 3 criteria; T194 gets a note only.
EVIDENCE: .ledger/AGENTS.md:30; .ledger/engine.mjs:173 and cases start/block; L2371, L3162, L3203; packets/. UNBLOCKS: T183, T184, T185, T200.
UNDO: append-only, so only by superseding notes (weak undo). WRONG IF: D46 or an owner line limits takeover to the owner, or the recount finds a T184 criterion unmet. If undo must be real, fall back to b.

## Q4b. CLASS: GATE. BLOCKER: restart and apply were recorded as needing the owner's yes; one criterion is not met.
a) apply and restart now. b) hold; show the owner patch results as they are. c) apply a cut-down patch (loud /data only) as a new round.
PICK: b. Do not apply; who-format stays NOT MET (524 of 3066 lines) and the zip tests fall 21 to 15 of 24; the component check is inert until v2.0 is released.
EVIDENCE: L3092, L3180, L3183; plan/kit-patch/README.md. UNBLOCKS: none (T188 stays packet-ready). UNDO: nothing done. WRONG IF: an owner line grants this restart.

## Q4c. CLASS: DECIDE. BLOCKER: D58/D59 are agent readings; T180 is a knowledge-page option.
a) yes, offline CPU scoring on copies only. b) no, wait. c) yes including page change.
PICK: a. Under D60 (work through the queue) plus free_to_run, score offline on copies; no page, no live code, no server on a used port.
EVIDENCE: L3092, L3195, L3208; kit/live/loop_permissions.json free_to_run. UNBLOCKS: KN. UNDO: ignore the result files. WRONG IF: the round needs a live file edit.

## Q4d. CLASS: DECIDE. BLOCKER: about 970k helper tokens today against a proposed 600k.
a) keep 600k/day, at most 3 concurrent, Sonnet/Haiku only. b) raise to 1M. c) no cap.
PICK: a. Today is already over: finish this vote and its checks, start no new builder rounds until tomorrow; log reported tokens per helper.
EVIDENCE: main-phase-report.md "Cost"; work-and-loop.md section 4. UNBLOCKS: loop pacing. UNDO: change one number. WRONG IF: the owner names another limit.

## Q5a. CLASS: DECIDE (choice); GATE (applying it). BLOCKER: neither shape is applied; applying is a contract release.
a) A, upgrade in place. b) B, new .ledger-v2. c) defer.
PICK: a. Record A as the working choice, no further rehearsals; T189/T190 (B only) not needed. A replayed 3066 old lines with 0 refusals; B's dry run passed 19/0 but `verify` still does not test v1 references.
EVIDENCE: L3157, L3186; plan/contract-v2.0-draft/decision-switches.yaml id 1. UNBLOCKS: part of T182 only. UNDO: switch the note; nothing applied.
WRONG IF: a full replay under A refuses a line, or enforcement is turned on and strands open tasks.

## Q5b. CLASS: VIEW (wording as read). BLOCKER: the sentence must be the owner's; the north-star.yaml statement is an agent draft.
a) quote the recorded goal. b) use north-star.yaml `statement`. c) leave blank.
PICK: a. Show as PROVISIONAL: "Clean, lean, polished knowledge consolidation that educates humans extremely fast, across depth and breadth of all news."; layer names Pulse, Area, Understanding; label the source as the GO.md record (an agent-written block), not a verified verbatim quote; contract untouched.
EVIDENCE: GO.md "Goal (owner, 2026-11-25/26)"; memory project_layers_concept.md; contract-v2.0-draft/north-star.yaml. UNBLOCKS: a review-sheet item; T182/T187 stay gated.
UNDO: delete the draft line. WRONG IF: the owner does not recognise the words.

## Q5c. CLASS: DECIDE. BLOCKER: MAVEN-FACT has no licence found.
a) keep scoring-only as L724. b) end it, no further use. c) train on it (L2756's licence condition is not met).
PICK: a. Keep internal scoring only, every number tagged "licence unknown, Wikipedia text, factuality only", never inside an acceptance bar or a released claim.
EVIDENCE: L724, L2756, L3166, L3167. UNBLOCKS: T182 q4 (as a confirm on the sheet). UNDO: drop the MAVEN rows from reports.
WRONG IF: the open-licence-only rule (memory feedback_open_source_intake) is read to override the L724 exception; then b.

## Q6. CLASS: VIEW (first view, where flow is off, how it reads); DECIDE (provisional sub-concept source). BLOCKER: no sub-concept hierarchy with truth exists.
a) IPTC level 2 candidates. b) developments under their Area. c) keep the gap line.
PICK: a. List offline, for the owner to look at, IPTC level 2 marked "candidate, not answered": in runs-v7 3571 of 3604 records have a node below level 1, but decisions there are only ANSWER_L1 (1999) or ABSTAIN (1572); no page edit.
EVIDENCE: demo/mockups/structure-live/runs-v7/trace/chain.jsonl (topic_landing.out; specs/iptc_condition_v0.json l2_of); L2901 weak output wired PROVISIONAL; L3059 no placement bar. b is weaker: developments lose to headline-only (L3020).
UNBLOCKS: evidence for T179; PAGE stays gate:live-change. UNDO: delete the listing. WRONG IF: the owner reads the listed nodes as noise.

## Q7. CLASS: DECIDE. BLOCKER: three rules failed on ECB+ test; that split is spent.
a) per-source threshold (no labelled sample for our sources). b) rescale entity/evidence terms, new round on unseen data. c) keep 0.04, PROVISIONAL.
PICK: b, with c as the page state. Tune on ECB+ train, score once on ECB+ dev (found: 40 docs, 8 topics, absent from the fixture), bars L3018 verbatim; any pass stays PROVISIONAL (small, mention sentences only).
EVIDENCE: L3018-L3020, L3039-L3043; simulation/fixtures/knowledge/ecbplus-docs.json (train 574, test 206); /tmp/claude-0/-workspace/3ed8559b-0aa2-49c4-a429-a0452a913be2/scratchpad/ecbplus/dev_small.parquet (volatile; copy first).
UNBLOCKS: KN. UNDO: page unchanged; discard result. WRONG IF: dev_small was already used for tuning, or is gone (then c; never rescore test).

## Q8. CLASS: VIEW. BLOCKER: R7 wording and READINGS are text readers see or spec readings awaiting an owner yes.
a) show current text with what each reading was tested on. b) approve as is. c) remove from page.
PICK: a. Prepare one sheet; keep "Draft wording, owner to confirm (R7)"; state that "large = major or above" was exercised on 4 major items only and the decay timing only on a synthetic stream.
EVIDENCE: projects/world-state/ledger_split.py:18-19; simulation/index.html:328. UNBLOCKS: nothing until the owner looks. UNDO: delete sheet. WRONG IF: a recorded yes exists.

## Q9. CLASS: GATE (money). BLOCKER: cap 2.5 vs 10 USD.
a) keep 2.5, zero loop spend. b) raise to 10. c) zero cap.
PICK: a (recorded default, nothing to decide): 0 hosted calls.
EVIDENCE: L2169 (D43), L3037 V6, L2842. UNBLOCKS: none. UNDO: none needed. WRONG IF: any hosted call appears in the loop's logs.

## Q10. CLASS: DECIDE. BLOCKER: SENTiVENT is the only on-disk accuracy judge for direction; project rule is scoring only.
a) no training; crosswalk mapping used for scoring only. b) train on part of it. c) drop it.
PICK: a. Also correct the record: the ext direction rules were tuned on a SENTiVENT select half, so only the once-scored confirm half (0.859 all items) is clean; no more tuning against it.
EVIDENCE: data/anchors/sentivent/LICENCE.txt; L1727, L2870, L2895; direction_v1.py docstring ("no SENTiVENT in any fit"). UNBLOCKS: closes T173 q1 provisionally. UNDO: owner grant reopens training.
WRONG IF: L2895's confirm half turns out to have been used in tuning.

## Q11. CLASS: DECIDE (keep warn); turning it on needs a decision line, which is the owner's D-number.
a) keep warn, require acceptance and steps on every new task by practice. b) enforce now. c) enforce no-acceptance only.
PICK: a. Keep warn; new rounds must carry a bar written first. T171-T178 (8 tasks) have neither acceptance nor steps.
EVIDENCE: L2805-L2844, L3045, L3047; decision-switches.yaml id 6 (enforcing strands stepless tasks). UNBLOCKS: none. UNDO: n/a.
WRONG IF: a task filed after this note starts without acceptance.

## Q12. CLASS: DECIDE. BLOCKER: three defaults with no outside truth.
a) keep 26-row seed, country grain, current weights, all PROVISIONAL. b) cut to 6 and refit weights. c) hide world state.
PICK: a. Keep, and print with each score: 0 of 26 resources meet the 4 measurement conditions; the weight grid FAILED (hits 21-28, move 4 against a bar of 1) and shows neither that weights matter nor that they do not.
EVIDENCE: L3037, L3130, L3146, L3153; defaults.md. UNBLOCKS: nothing new (DEF done). UNDO: re-run resource steps, CPU. WRONG IF: a score is shown without PROVISIONAL.

## Q13. CLASS: DECIDE. BLOCKER: "100 fired claims" is a sample size over 6,780 rows with no draw rule (L3206).
a) simple random sample of 100 claim rows, no replacement. b) one claim per story from 100 random stories (changes the estimand). c) stratify by amount/condition link.
PICK: a. Before any reading, pin: direction_v1.py and lexicon sha, runs-v7 filter of reconcile.json (6,780 rows, 1,184 stories), rows sorted by (article id, claim index), ordered by sha256("I5-draw-1"+key), first 100, no replacements; literal and binding checks written out first; report k/100, Wilson interval, distinct stories, story-bootstrap interval; label "text-validated, not truth". The 0.80 bar is the point share as written (80/100 has a 95% lower bound near 0.71: say so).
EVIDENCE: plan/ledger-task-list.yaml:389-407; L3206; runs/pulse/q-i5prep/reconcile.json. UNBLOCKS: T193's draw (run still follows Q1 and T192). UNDO: discard the unread list.
WRONG IF: re-running the rule gives a different 100, or the code sha changed between draw and read.

## Biggest doubts
- Q1/T192: L2446 says the question would be re-asked open-ended; I rely on D60 delegating it, and the 880 stories have been reused for many settings.
- Q4a is not truly undoable; Q5b's "owner words" come from an agent-written GO.md block.
