# Voter A, lens: THE GOAL [S2] (2026-12-05). Independent vote; no other voter file read.
Goal test used: does it move the World engine toward a CPU reader inside tolerance (d), or the owner's knowledge goal? If not, do the cheapest safe thing.
Only Q1, Q2, Q3 (engine) and Q6 (knowledge) move a goal. The rest is bookkeeping: close it cheaply, spend no builder on it.
Paths: KP=/workspace/knowledge_pipeline, I5=$KP/integration-2026-12-05, L#### = $KP/.ledger/ledger.jsonl (`sed -n NNNNp`).

Q1. CLASS: DECIDE (the engine-change part is GATE). BLOCKER: no written unit/pass rule/missing-answer rule, so I4 may not run (L3165); a bar from a partial pipeline is barred (L2446).
a: the rule already on record: 180 engine outputs over the 880, pass = worst ratio_d <= 1 (D-0004); unanswered questions go to Clef; requests removed per story always reported.
b: a new per-story pass rule (no per-story tolerance has been measured).  c: a daily-rate rule (not measured either; needs a new tolerance first).
PICK: a. Record it PROVISIONAL before the tool arm: same-text fit and scoring stated; also report max ratio, median, share inside, answered share, requests removed (same grouping); no silent "no" fill, no classify.py edit, no regrouping adopted. "Passes but removes 0 requests" is reported as passing (d), NOT as GPU relief; no worth-using bar is invented.
EVIDENCE: CLAUDE.md Goal; `node tools/ledger.mjs show D-0004` / F-0020 / F-0134 (0 of 17 requests removed) / F-0138 (full text passes only at about 8% answered); decision-3-brief.md.
UNBLOCKS: T192, T193, T198 gate:decision-3 (the "HOLD lift by name" for a new scoring script rests on D58/D59/D60, see Q4c; the tally should confirm it).
UNDO: one superseding note; re-score saved outputs under the owner's rule. | WRONG IF: the owner says the engine is judged per story or by daily rate, or the router-only arm fails to reproduce 66.7% / 1.50 (L2568).

Q2. CLASS: DECIDE (changing step 3's bar would be GATE). BLOCKER: 0 of 16 keys have exact public truth; proxies are 6 on one reading, 3 on another (N-0056); raters are ruled out.
a: three labels: exact public set = accuracy; proxy = "proxy check", never accuracy, closes nothing; none = "agreement with Clef". Step 3 stays open.
b: accept proxies as truth for those keys and close step 3 on them.  c: a model jury (Clef/Jev/Sonnet) as truth.
PICK: a. Adopt the labels; a split key counts as none; next in-step-3 CPU work is to freeze the step-3 sample list the method describes (student-predicted positives plus stratified negatives, C-0011), labels not claimed.
EVIDENCE: I5/b3-truthmap/truth_map_v2.tsv and notes.md (count command inside); t181-judges/notes.md; L3205; `node tools/ledger.mjs show S-0003`.
UNBLOCKS: nothing gated on truth is released as a method step; it fixes the labels for I4/I5 reports.
UNDO: relabel reports; delete the frozen sample file. | WRONG IF: a free, licensed set on disk is found whose label matches a key's question wording (then that key moves to exact).

Q3. CLASS: GATE. BLOCKER: CLAUDE.md (owner's rule) says "12 steps, in order, as written"; no recorded decision lets 4-11 run first, and D60's words do not change method order.
a: hold the order; do only step-3 work (Q2 sample) plus the integration rounds that are not method steps (I4 under Q1).
b: run 6-11 on CPU as "agreement with Clef, out of order, closes no step".  c: rewrite step 3 around proxies and close it.
PICK: a, and put b to the owner as one yes/no line at the top of the sheet (it is the largest lever left: full-text student, thresholds, learning curve). The team should not grant it to itself.
EVIDENCE: `grep -n "in order" /workspace/CLAUDE.md`; I5/review.md section 1; F-0139 (step 8 already ran ahead: record that, do not treat as precedent).
UNBLOCKS: nothing now; B4, B5, B6, S04p, S05off, S07c, S08b, S11p stay gated.
UNDO: nothing to undo. | WRONG IF: an owner line or D- decision is found that already allows later steps before step 3 closes.

Q4a. CLASS: DECIDE (bookkeeping; no goal movement). BLOCKER: held by S?; done by another label is refused (L3162, rule not-owner, D46 L2371).
a: open takeover: `block` then `start` under the real label (T183, already blocked: `start` only), note quoting D60 verbatim and marked "team reading, not owner words"; verdicts by a different agent; failures stay.
b: write lines as S? (forging).  c: leave all five open for the owner.
PICK: a for T183 (FAIL verdict), T184, T185 (FAIL), T200 (FAIL); T194: take over, note PARTIAL 2 of 4, stay blocked, no done. Never fill the packets' W slot with words the owner did not say. T184 pass only after a blind recount agrees on all 3 criteria.
EVIDENCE: I5/packets/close-T18{3,4,5}.md, close-T194.md, close-T200.md; engine.mjs: `start` sets t.who = l.who (`grep -n -A6 "case 'start':" $KP/.ledger/engine.mjs`); `done` checks it.
UNBLOCKS: T183, T184, T185, T200 closes; T194 record; T187 stays (needs Q5).
UNDO: ledger is append-only: a correction note; a verdict cannot be removed (weakest point of this pick). | WRONG IF: D46 or the contract text says takeover needs the owner; then c.

Q4b. CLASS: DECIDE. BLOCKER: patch is unchecked by anyone else, restarts a service, and moves LedgerKit tests from 21/24 to 15/24; its who criterion is NOT MET (L3180).
a: apply and restart :18766.  b: do not apply now.  c: apply only the loud /data viewer part.
PICK: b. Leave the patch on file; revisit when the ledger shape is applied. It moves no goal.
EVIDENCE: L3180; integration-2026-12-03/plan/kit-patch/README.md.
UNBLOCKS: nothing (T188 stays gated).
UNDO: none needed. | WRONG IF: a missing side file is shown to have served the owner wrong data with status 200 (then c, checked first).

Q4c. CLASS: DECIDE. BLOCKER: D58/D59 are agent readings; unclear whether offline scoring of page options is inside them.
a: yes for CPU scoring on copies into new folders; no page or live pipeline change.  b: no.  c: yes including page change.
PICK: a (also covers a new, separate scoring script such as the I4 arm); marked as resting on an agent reading. It releases no T180 run by itself (see Q7).
EVIDENCE: L3092, L3195, L3208.
UNBLOCKS: queue KN gate:scope-D58 for offline work only.
UNDO: delete the new folders; results marked void. | WRONG IF: the owner reads D58 as excluding knowledge-page evidence.

Q4d. CLASS: DECIDE (D60 asks the session to find the tempo). BLOCKER: about 970k helper tokens today; no limit from the owner.
a: 600k helper tokens a day (6 Sonnet, 12 Haiku, 20 local MM3, 0 USD, 0 GPU jobs).  b: no limit.  c: 300k.
PICK: a, plus: builders go only to goal items (Q1/Q2/Q6); housekeeping done inline; today is already over, so no further builder launches today beyond this vote.
EVIDENCE: I5/work-and-loop.md section 4; main-phase-report.md Cost; memory note that the owner watches tokens.
UNBLOCKS: loop pacing.
UNDO: change the number. | WRONG IF: the owner states another limit.

Q5a. CLASS: DECIDE for the choice; applying it is GATE (contract release). BLOCKER: shape not chosen (L3142).
a: upgrade in place.  b: new .ledger-v2.  c: leave open.
PICK: a, PROVISIONAL, apply nothing, no more rehearsals.
EVIDENCE: GO.md DIRECTION 2026-12-03 ("reuse everything, add the join"); fable-integration-validation-plan.md.
UNBLOCKS: T182 item 1; plan texts can assume A.
UNDO: change one note. | WRONG IF: a replay of all old lines under the v2.0 draft refuses any line (L3157 says 0).

Q5b. CLASS: DECIDE (provisional draft only; final words and any 00.1 edit stay the owner's). BLOCKER: north-star.yaml statement is an agent draft; decision 2 unanswered.
a: adopt the yaml draft sentence.  b: draft quoted from the owner's recorded words: the GO.md goal "knowledge consolidation that educates humans extremely fast, across depth and breadth of all news" with layer names semantic / knowledge-relations / evidence.  c: leave empty.
PICK: b, in the draft file or a note, labelled PROVISIONAL with its source line; yaml's sentence shown beside it as the other candidate. Check the layer names against the owner's own text first; if they are agent words, leave names open.
EVIDENCE: `grep -n -A3 "Goal (owner, 2026-11-25" /workspace/GO.md`; GO.md "Owner asks" 2; contract-v2.0-draft/north-star.yaml.
UNBLOCKS: T182 item 2 provisionally; T187 inputs.
UNDO: restore the draft line. | WRONG IF: the quoted words or names turn out to be a session paraphrase, not the owner's.

Q5c. CLASS: DECIDE. BLOCKER: L2756 allows MAVEN training only after a licence check; no licence was found.
a: keep scoring-only.  b: train.  c: drop MAVEN-FACT.
PICK: a; nothing trained, nothing redistributed.
EVIDENCE: L724, L2756, L3167.
UNBLOCKS: T182 item 4; T173 half.
UNDO: one note. | WRONG IF: a licence file for MAVEN-FACT is found.

Q6. CLASS: VIEW (first view, where the flow is off) + DECIDE (sub-concept source). BLOCKER: only the owner can say which flow is off; no sub-concept tree exists.
a: IPTC level 2 under level 1.  b: developments under their Area.  c: keep the gap line.
PICK: a, PROVISIONAL: offline coverage table on windows 101 and 102 first (share of articles and developments that get a level-2 child; share with none shown as such). No page change. For the VIEW part prepare before/after screenshots in /workspace/_remove only.
EVIDENCE: GO.md "Honest limits" and Flow; L3144; b is already a cross-tab, not a strict child (36-38% disagree, verify-ladder.md).
UNBLOCKS: T179 q2 evidence; q1, q3 stay.
UNDO: delete the table. | WRONG IF: level 2 is empty or "mixed" for most developments (report it; c then stands).

Q7. CLASS: DECIDE. BLOCKER: three threshold rules failed on ECB+ test (L3039, L3041, L3043); no fresh held-out split is named.
a: per-source threshold from a small public sample.  b: rescale similarity terms, new round.  c: keep 0.04, label PROVISIONAL.
PICK: c. No new round on a test already scored repeatedly.
EVIDENCE: L3043, L3055; decision-layer.md R-T180.
UNBLOCKS: T180 recorded as c for now.
UNDO: one note, then pre-register a or b. | WRONG IF: a licensed, dated, multi-source labelled set not used before is on disk (then one pre-registered round of a).

Q8. CLASS: VIEW. BLOCKER: wording as read; page already says "Draft wording, owner to confirm (R7)".
a: keep the draft label and show the text on the review sheet.  b: approve it for the owner.  c: remove the text.
PICK: a; copy the R7 line and the two READINGS strings verbatim onto the sheet.
EVIDENCE: simulation/index.html (grep "R7"); projects/world-state/ledger_split.py:18; L2839.
UNBLOCKS: nothing; T176 waits on the look.
UNDO: none. | WRONG IF: an owner yes on this wording is found in the ledger.

Q9. CLASS: GATE (money). BLOCKER: 2.5 vs 10 USD.
a: recorded 2.5 USD stays, loop spends 0.  b: raise to 10.  c: bounded yes per hosted round.
PICK: a (no change); nothing to ask until a hosted round is actually proposed.
EVIDENCE: L2169 (D43), L2842, L3037 V6.
UNBLOCKS: none.  UNDO: none.  WRONG IF: any hosted call appears in loop logs.

Q10. CLASS: DECIDE. BLOCKER: SENTiVENT: annotations CC BY 4.0, article text excluded, local file says scoring only; it is the one outside judge for direction.
a: scoring only; crosswalk mapping allowed for scoring.  b: train on it and the crosswalk.  c: train on part, hold out a part.
PICK: a. Training would spend the only judge for little engine gain (finance text, not the 16 keys).
EVIDENCE: L2830, L3166, L2756; b3-truthmap/notes.md; t181-judges/notes.md.
UNBLOCKS: T173 provisionally closed as "no training".
UNDO: one note, then a pre-registered split. | WRONG IF: the owner's own words already grant training on it with the licence met.

Q11. CLASS: DECIDE (an enforcing decision line is a D-number, owner words only, so the team cannot write it). BLOCKER: two rules warn only.
a: enforce now.  b: stay warn; session files every new task with 1-6 acceptance lines and 2-4 steps.  c: drop the rules.
PICK: b.
EVIDENCE: engine.mjs:133, :166; D46 L2371 (promotion pattern); decide skill section 5.
UNBLOCKS: queue no-acceptance / no-steps item closed as "practice".
UNDO: enforce later. | WRONG IF: a new task is filed without steps or acceptance after this note.

Q12. CLASS: DECIDE. BLOCKER: T171, T175, T178 have defaults but no owner answer.
a: keep 26-row seed, country grain, current weights, all PROVISIONAL.  b: switch.  c: leave unlabelled/open.
PICK: a; for T178 say weights are NOT shown to be harmless (grid moves hits up to 4 units, L3146).
EVIDENCE: I5/defaults.md; L3037; L3130, L3146.
UNBLOCKS: nothing new; stops re-asking.
UNDO: rerun resource rounds (CPU, under 1 h). | WRONG IF: a page or report shows these as measured.

Q13. CLASS: DECIDE. BLOCKER: 100 is a sample size; 6,780 fired non-finance rows in 1,184 stories and no draw rule (L3206).
a: order all rows by sha256("I5-draw-v1|story id|row key"), walk the order, skip a story already taken, take the first 100.  b: uniform rows, no story cap.  c: only the condition-linked (78) and amount rows.
PICK: a; write rule, row key, population file and its sha before anyone reads a drawn row; report Wilson interval and the condition-linked subset separately (descriptive). "Validator checks pass" is not called accuracy.
EVIDENCE: L3206; projects/world-state/runs/pulse/q-i5prep/reconcile.json; plan/ledger-task-list.yaml I5 criterion 3.
UNBLOCKS: T193 draw rule (still needs Q1).
UNDO: discard the draw before scoring; after scoring it stands. | WRONG IF: the rows cannot be rebuilt to 6,780 with a stable key, or one story supplies two rows.

## Biggest doubt
Even if every pick is adopted, the engine barely moves: Q1 only lets the tool arm be measured, and the settings that pass today save no Clef request (F-0134). The real levers sit behind Q3, which I think only the owner can open.
