# Voter C, lens: risk and reuse [S2] (2026-12-05)
L#### = research ledger line (`sed -n 'NNNNp' knowledge_pipeline/.ledger/ledger.jsonl`). F-/D-/C- = `node tools/ledger.mjs show <id>`. Paths under knowledge_pipeline/ unless said. All adopted picks are PROVISIONAL; "note" = a DECISION-LAYER research note.
## Q1 decision 3 (unit, pass rule, missing answers)
Q1. CLASS: DECIDE (reporting rule). GATE: the engine change, and any "worth using" bar.
BLOCKER: I4 may not run until the rule is written (L3165); a new bar from a partial pipeline is forbidden (L2446).
OPTIONS: a) recorded tolerance (d) on engine outputs, no engine change, savings reported with no bar. b) new daily-rate or per-story bar. c) wait for the owner.
PICK: a. Unit = the 180 engine outputs; pass = worst ratio <= 1 under D-0004 (share inside and median also shown); unanswered keys filled from Clef (no code change), an all-CPU "unsure = no" arm descriptive only; always print answered share and whole Clef requests removed; label "agreement with Clef"; one new copied script as the named HOLD lift.
EVIDENCE: D-0004, F-0020 (recorded before data); F-0134 (0 of 17 requests removed), F-0138; ledger-task-list.yaml I4 owner_needs; `sed -n 2446p`.
UNBLOCKS: T192, then T193, T198.
UNDO: superseding note; the new script and its git-ignored results stay unused; re-score saved per-story answers. | WRONG IF: the router-only arm does not reproduce 66.7% within 0.03 (I4 abandon rule), or any text calls a pass "worth using" while requests removed is 0.
## Q2 truth where no public set exists
Q2. CLASS: DECIDE.
BLOCKER: 0 of 16 priority keys have exact public truth (b3-truthmap/truth_map_v2.tsv).
OPTIONS: a) none: such keys are "accuracy unmeasured", results are agreement with Clef; proxies shown as proxies. b) accept weak proxies as truth. c) model jury as truth.
PICK: a. Keep the truth map as is; a proxy score may be printed only beside the word "proxy" with its licence, never as a pass bar; unclear-licence sets add nothing new.
EVIDENCE: `cat integration-2026-12-05/b3-truthmap/notes.md` (exact 0, proxy 6, none 10); L3205; memory feedback_no_human_labels, feedback_open_source_intake; loop_permissions.json card_rules.
UNBLOCKS: nothing gated on truth (S04p, S05off, S08b stay gated).
UNDO: relabel rows; the map is reused. | WRONG IF: a file on disk with an open licence labels one of the 16 keys with its direction on general news.
## Q3 later method steps before step 3 closes
Q3. CLASS: DECIDE, but the permissive options break a recorded rule.
BLOCKER: step 3 as written needs human raters (banned); CLAUDE.md says "12 steps, in order, as written".
OPTIONS: a) keep order; do only in-step-3 work and read-only reading of finished runs. b) run 6, 7 candidates, 9, 10, 11 dry run as labelled pre-work. c) redefine step 3 with proxies and close it.
PICK: a. Release no gate:method-order item. Meanwhile prepare the part of step 3 that needs no rater or GPU (the sample manifest: Clef positives, rule disagreements, about 300 negatives), and put the exact exception wording on the review sheet. If the other voters pick b, it breaks that CLAUDE.md line; if adopted anyway it needs the owner's exception, labels "pre-step, agreement with Clef, closes no step", and must exclude step 5.
EVIDENCE: `grep -n "in order" /workspace/CLAUDE.md`; S-0003; queue.yaml header gate:method-order; review.md row B4-B7; F-0139 already ran ahead and is not a precedent. Counter-fact: the method doc line 19 says order is "by expected return on effort", not dependency.
UNBLOCKS: none of B4, B5, B6, S07c, S11p.
UNDO: nothing to undo; the sample manifest is one new file. | WRONG IF: a recorded decision already lets later steps run (`node tools/ledger.mjs board`; I found none cited).
## Q4a closing T183, T184, T185, T194, T200
Q4a. CLASS: DECIDE.
BLOCKER: held by S?; `done` by another label is refused (D46, L2371; L3162).
OPTIONS: a) open takeover under D44's recorded authority, verdict by a third label. b) leave open. c) write lines as S? (forging; excluded).
PICK: a. Rehearse the packet commands on a scratch copy of .ledger first; then, per packet, `block` (reason cites L2327 = D44, D60, L3162) and `start` under this session's own label; another agent gives the verdict. Results as recorded: T184 pass only after a blind recount agrees on all 3; T185 and T200 FAIL; T183 FAIL (C-0013 note not met, note goes on F-0020); T194 gets a PARTIAL note and stays blocked.
EVIDENCE: `sed -n 2327p` (D44 authorises takeover of stale tasks held by earlier sessions, for closing with cited evidence plus independent check); engine.mjs:171-175, 184 (`start` sets holder; self-verdict refused); packets/.
UNBLOCKS: T183, T184, T185, T200 close; T194 recorded.
UNDO: ledger is append-only: only a correcting line, or re-`start` after a fail. Hence the rehearsal. | WRONG IF: a later decision narrows or ends D44, or the rehearsal refuses a line or marks a met criterion as met-failed with no per-criterion note beside it.
## Q4b ledger-tool patch and viewer restart
Q4b. CLASS: DECIDE (our tool, our viewer; not on the D60 reserved list; D58 had listed restarts, D60 delegates the ask).
BLOCKER: T188 patch built on copies, not applied (L3180, L3184).
OPTIONS: a) apply, test, restart :18766. b) apply, no restart. c) hold.
PICK: a. Apply in warn mode, rerun the 6 tests and a replay (0 refusals), stop the viewer by verified PID, start with `./service.sh start ledger-viewer`, check /data 200; any failure: reverse and restart. Record the who criterion as NOT MET and the zip tests as 21 -> 15.
EVIDENCE: `git apply --check .../plan/kit-patch/i3a.patch` passes today; base sha256 of cp.mjs and engine.mjs match kit-patch/README.md; both files clean in git.
UNBLOCKS: T188; one of T191's dependencies.
UNDO: `git apply -R` the patch, restart the viewer; no ledger line is rewritten. | WRONG IF: the live /data returns 500 (a side file missing), or a live writer (ledger_sync.py, gates_auto.py) is refused.
## Q4c do D58/D59 reach offline scoring of page options
Q4c. CLASS: DECIDE.
BLOCKER: queue KN gate:scope-D58; D58 and D59 are agent readings (L3092, L3195).
OPTIONS: a) yes: offline CPU on copies only. b) no. c) yes including page edits (excluded).
PICK: a. Offline scoring on copies, new output folders, own spare port if any; no page, pipeline, bench :18770 or 00.1 change.
EVIDENCE: L3092, L3195, L3208 (D60 delegates needs-you items); GO.md HOLD bars changing page and pipeline, not reading them.
UNBLOCKS: KN may leave gate:scope-D58 (see Q7 for what it may run).
UNDO: ignore the output folder. | WRONG IF: `git status` shows any change under demo/mockups or simulation after the run.
## Q4d daily token limit and tempo
Q4d. CLASS: DECIDE (loop pacing; the owner may overrule).
BLOCKER: about 970k helper tokens today; the loop proposed 600k a day (main-phase-report.md).
OPTIONS: a) 600k helper tokens a day, at most 3 Sonnet at once. b) 1M a day. c) no cap.
PICK: a. Keep the recorded 600k and its day counts (6 Sonnet, 12 Haiku, 20 local MM3); today is already over, so after this vote only record keeping today; report actuals each round.
EVIDENCE: decision-layer.md row G4e; review.md section 2; ~/.claude/CLAUDE.md token rule.
UNBLOCKS: pacing only.
UNDO: change the number. | WRONG IF: a day's reported tokens pass 600k without a stop.
## Q5a research ledger: upgrade (A) or new (B)
Q5a. CLASS: DECIDE for the choice on drafts; GATE for applying it (contract release).
BLOCKER: decision 1 unanswered (L3142).
OPTIONS: a) A in place with a v2.0 release. b) B new .ledger-v2. c) wait.
PICK: a. Prepare A only: one history, v1.0 ids kept, no path rewrites; T189 and T190 become not needed.
EVIDENCE: GO.md "Rebuilding is overkill: reuse everything"; 3,066-line replay 0 refusals (L3157, L3160); queue.yaml T189/T190 "shape B only".
UNBLOCKS: T182 item 1 (not T182 as a whole); shapes T187, T191.
UNDO: nothing applied; switch the draft target. | WRONG IF: a dry run of A changes any real .ledger file or refuses an old line.
## Q5b north-star sentence and layer names
Q5b. CLASS: VIEW (the owner's own sentence).
BLOCKER: contract rule keeps it DRAFT until the owner signs.
OPTIONS: a) show a PROVISIONAL draft for reading. b) team adopts it as final. c) leave blank.
PICK: a. One page: the 12-03 draft (structured knowledge on a CPU; repeats as depth; what changed and what it affects; evidence for each) and the three layer-name options side by side, equal length; keep the DRAFT mark; record no D line.
EVIDENCE: GO.md DIRECTION 2026-12-03 decision 2; packets/close-T184.md criterion 3 (L3069); 00.1 draft section 6 in _remove/knowledge-viz-plan/.
UNBLOCKS: nothing until read (T182, T187, T201 stay).
UNDO: delete nothing; the draft is ignored. | WRONG IF: the draft appears anywhere without DRAFT, or in a released contract.
## Q5c MAVEN-FACT scoring-only exception
Q5c. CLASS: DECIDE (keeping the recorded state; any widening is GATE).
BLOCKER: no licence found (L3167), against the open-source intake rule.
OPTIONS: a) keep L724 exactly: internal scoring only. b) end it, stop using (delete nothing). c) allow training.
PICK: a. Keep, no widening: not trained on, not redistributed, git-ignored; every MAVEN figure says "licence unknown"; never a pass bar, ship gate or product claim.
EVIDENCE: `sed -n 724p`, `sed -n 3167p`; L2756 allows training only after a licence check, which failed; L724 is later and more specific than the 10-31 intake memory.
UNBLOCKS: T182 item 4.
UNDO: end it: mark the MAVEN scores unused. | WRONG IF: `grep -rn maven` finds it in a training input, or a gate that depends on it.
## Q6 Knowledge page and sub-concept source (T179)
Q6. CLASS: VIEW for first screen, which flow is off, placement. DECIDE for a provisional sub-concept source and parking C2.
BLOCKER: "flow is off" has no meaning from the owner (split 1-1-1, L3037); no sub-concept hierarchy today.
OPTIONS: a) IPTC level 2 under level 1, listed offline. b) keep the gap line only. c) Subarea or Capability.
PICK: a. List IPTC level 2 per level 1 from existing runs in one local look file, marked PROVISIONAL with its weak accuracy; page unchanged (gap line stays) until viewed; park C2. Capability is excluded for now (stability MISSED, L2496).
EVIDENCE: `sed -n 3054p`, `sed -n 2496p`; L2743 (teacher level-2 0.340 on MN-DS, scoring only); GO.md "sub-concept cannot be derived as a hierarchy today".
UNBLOCKS: T179 items 4 and 5 only; PAGE stays gated.
UNDO: ignore the look file. | WRONG IF: level 2 puts most developments of a window under one child, or is missing for most articles.
## Q7 developments grouping fix (T180)
Q7. CLASS: DECIDE.
BLOCKER: three registered rules lost to a headline list on ECB+ test; two tries used (L3043).
OPTIONS: a) per-source threshold on a labelled sample. b) rescale similarity terms, new round. c) keep 0.04, keep PROVISIONAL.
PICK: c. Keep 0.04 and the PROVISIONAL tag; run nothing on ECB+ test again. A later b needs fresh data and the old bar verbatim: dev_small (40 docs, 8 topics) is on disk only in an old session's /tmp folder and was used once to tune a different join (L2953), so it is small and not clean.
EVIDENCE: L3039, L3041, L3043; check-developments-ecb.py line 11 (PQ under /tmp); page tags developments PROVISIONAL (demo/mockups/knowledge-raw/index.html:726).
UNBLOCKS: KN can close as "no run"; PAGE stays gated.
UNDO: file round b later. | WRONG IF: an unused, adequate, open-licence split is on disk (then b is worth one registered round).
## Q8 R7 wording and READINGS text (T176)
Q8. CLASS: VIEW (wording as read).
BLOCKER: readers see "Draft wording, owner to confirm (R7)"; no yes recorded.
OPTIONS: a) prepare one look file. b) team approves. c) remove the draft text.
PICK: a. Put the R7 panel text and the two READINGS sentences in one local file; page and "awaiting an owner yes" marks unchanged. Flag that ledger_split.py:3 is reported to cite a yes (L2744) that was for something else (12-03 digest V5).
EVIDENCE: `grep -n R7 simulation/index.html`; ledger_split.py:18-19; L2839.
UNBLOCKS: none.
UNDO: ignore the file. | WRONG IF: an owner yes for this wording is already on record.
## Q9 hosted spend cap (T177)
Q9. CLASS: GATE (money).
BLOCKER: 2.5 or 10 USD.
OPTIONS: a) stays 2.5 with a bounded yes per hosted round. b) 10. c) 0.
PICK: a (state of record, not a new decision): loop spends 0; ask stays on the review sheet.
EVIDENCE: L2169 (D43), L3037 V6; loop_permissions.json needs_owner_yes.
UNBLOCKS: none.
UNDO: n/a. | WRONG IF: any hosted cost appears in this loop's runs.
## Q10 training on SENTiVENT and crosswalk (T173)
Q10. CLASS: GATE for training; DECIDE for a scoring-only crosswalk.
BLOCKER: the project licence note says scoring only.
OPTIONS: a) no training; crosswalk for scoring only. b) train (annotations are CC BY 4.0). c) drop SENTiVENT.
PICK: a. Reuse field_crosswalk_v1 and truth map for scoring; train nothing; keep the training ask open.
EVIDENCE: `cat data/anchors/sentivent/LICENCE.txt`; L2869, L2870, L3166; LICENSE excludes the source news text.
UNBLOCKS: none new.
UNDO: n/a. | WRONG IF: a training script reads data/anchors/sentivent.
## Q11 enforce no-acceptance and no-steps
Q11. CLASS: DECIDE.
BLOCKER: both rules warn often (9 and 12 warnings) but are not enforced.
OPTIONS: a) enforce both. b) keep warn; write acceptance and steps on new tasks. c) enforce one.
PICK: b. No mode line. Enforcing needs a `decision` line (D-ids are the owner's words) and, with no-steps on, old open tasks such as T171-T177 could not be restarted without rework.
EVIDENCE: `grep -o '"rule":"no-[a-z]*"' .ledger/ledger.jsonl | sort | uniq -c`; D45-D46 (L2370, L2371) show promotion came from owner words.
UNBLOCKS: none.
UNDO: enforce later with one line. | WRONG IF: new tasks filed after the note still raise either warning.
## Q12 recorded defaults (T171, T175, T178)
Q12. CLASS: DECIDE.
BLOCKER: owner has not picked.
OPTIONS: a) keep: 26-row seed, country, current weights, all PROVISIONAL. b) change one. c) block resource work.
PICK: a. Keep, tasks stay open, rows stay "guess"; say that the weight grid FAILED, so nothing shows the weights do or do not matter (L3130, L3146).
EVIDENCE: L3037 V5; defaults.md; L3153 (0 of 26 measured).
UNBLOCKS: none (already running as defaults).
UNDO: one correction line and a deterministic re-run of resource state. | WRONG IF: any page or note calls a resource or weight measured.
## Q13 drawing the 100 fired claims (L3206)
Q13. CLASS: DECIDE (a sampling rule; the I5 bar 0.80 on 100 is unchanged).
BLOCKER: 6,780 non-finance fired rows in 1,184 stories; no draw rule.
OPTIONS: a) one claim per story, hash-ordered, first 100. b) simple random rows. c) stratified toward amount or condition-linked rows.
PICK: a. Before anyone reads a claim: pool and filter exactly as q-i5prep/reconcile.json; story order by sha256("i5-draw-v1|"+article id); in each story the claim with the smallest hash of (id|claim index); first 100 stories. No stratum, no replacement except exact duplicate text (next in order, logged). Save the ids, sha256 of direction_v1 and of the runs-v7 inputs, and a copy of the 100 rows in the result folder.
EVIDENCE: L3206; projects/world-state/runs/pulse/q-i5prep/reconcile.json; ledger-task-list.yaml I5 acceptance 3.
UNBLOCKS: the sampling part of T193 (run still waits on Q1 and T192).
UNDO: discard the list before scoring; after scoring it may not be redrawn. | WRONG IF: a rerun gives different ids, or direction_v1 was tuned on these runs-v7 claims (then report precision as in-sample).
## One line
Q1 a | Q2 a | Q3 a | Q4a a | Q4b a | Q4c a | Q4d a | Q5a a | Q5b a(VIEW) | Q5c a | Q6 a(part VIEW) | Q7 c | Q8 a(VIEW) | Q9 a(GATE) | Q10 a(GATE for training) | Q11 b | Q12 a | Q13 a
Biggest doubt: Q3 a keeps the CPU-reader steps stalled, because step 3 cannot close as written; only the owner's exception or method change ends that.
