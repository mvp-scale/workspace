# GO: current handoff (rewritten 2026-12-05 by [S2], owner D67)

This file is the only handoff. Older handoffs are in `knowledge_pipeline/GO-history-*.md`: do not read or act on them unless the owner asks.

## Goal (owner D69, D70; open L3344, L3345)
Bring the mature seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; playbook 00 and 00.1, with claims and evidence) in as the new decision system: local, CPU, real time, non-agentic. It never used Clef. Judge each stage on its own outputs against its own goals and outside truth. Clef's questions and the Step 1 tolerance belong to one older consumer (the World Engine): labelled reference only, never the frame, the bar or the priority. Make no future-state asks before the foundation is built. The older goal line (World Engine on a CPU reader) and the sections below that depend on it are superseded as to priority.

Foundation map and build order: `knowledge_pipeline/integration-2026-12-05/foundation/foundation-map.md` (section 5, seven steps). Next item: step 1, one fresh window through all stages (running 2026-12-05, output in `.../foundation/step1/`, runner `kit/live/chain_windows.py`, network removed); prediction research L3346 on T158; check: window.json complete true, slow records = traced, all seven stages have output, 0 network calls. Then steps 2 to 7 in order.

## Loop tick (each wake)
Read this file, run `next_item.py --all`, check for new owner words and running jobs. Startable item: do it (predict, run, check, score, update queue, ledger). Nothing startable: one status line, re-arm hourly. Wake prompt: `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`. Do not stop the loop because `next_item.py` or `work-and-loop.md` says "stop".

## Authoritative plan and state (read in this order, only what the task needs)
1. This file.
2. `knowledge_pipeline/integration-2026-12-05/queue.yaml` with `next_item.py` (`--summary`, `--all`): what may start.
3. `.claude/skills/decide/SKILL.md`: how a blocked item gets decided.
4. Original plans: `docs/research/2026-10-18 Fable method.md` (12 steps) and `knowledge_pipeline/integration-2026-12-03/fable-integration-validation-plan.md` + `plan/ledger-task-list.yaml` (integration rounds).
5. `knowledge_pipeline/integration-2026-12-05/fable-alignment.md`: where we drifted from them.
Where `work-and-loop.md` or `decision-layer.md` (same folder, written earlier on 12-05) disagree with this file or the decide skill, this file and the skill win.

## Owner rules in force (research ledger; open the line before quoting)
- D59, D60: keep looping through the plan; needs-you items go to the decide skill unless the owner must view them; Sonnet agents in parallel.
- D61, owner words (open L3241): "if it aligns to our goals ... best practices, I would normally say yes ... If it's a blast radius concern, we can talk about it." AGENT READING, not the owner's words: a consensus, goal-aligned, evidenced, small-blast-radius recommendation is a yes without sign-off, and later method steps may run on CPU on copies as agreement with Clef, closing no step. See also World Engine D-0006 (go through the 12 steps; stop for raters, the engine change, hosted Jev with article text).
- D66, owner words (L3336): check in the code; keep solving with good decisions, best practice and data, following the original Fable plan. Commit only when the owner asks (each time); that line was read as a local commit, push not named. `work-and-loop.md` "No commit / stop" lines are superseded as to stopping only.
- Owner only: money or hosted calls, local GPU, deleting data, commit/push/publish, contract release, live engine switch or live pipeline code, human raters (banned), editing 00.1, restarting the bench :18770.
- Open conflict, apply the stricter: `kit/live/loop_permissions.json` holds an old 5090 grant (L2752); later records require a yes for GPU.

## Cadence
- Label every model action ([S2] style, see ~/.claude/CLAUDE.md). Builders Sonnet, checks blind Haiku plus local MM3 (`tools/mm3local` only; use per-question answers, ignore its overall gate line). Fable only if the owner names it.
- At most 3 builders at once, one CPU-heavy. Helper budget 600k tokens a day from 2026-12-06 (D62 lifted it for 12-05 only; that day ran roughly 5 million, an agent estimate from helper reports, not a ledger figure). Say the estimate before launching.
- Prediction in the ledger before a run, score after; wrong stays wrong; never move a bar after results; failed rounds stay failed.
- Only the main session writes ledgers. World Engine: `node tools/ledger.mjs`. Research: `cd knowledge_pipeline/.ledger && node cp.mjs`. Rehearse multi-line research-ledger changes on a copy first. Taking over a task of an earlier session label: only to close or park answered work, under D44 (L2327), `block` then `start`.
- No unattended job over 1 hour; CPU only (`CUDA_VISIBLE_DEVICES= WORLD_GPU=0`, `WE_RULES=rules_v2`). Python: World Engine services use `/workspace/kev/.venv/bin/python` (CLAUDE.md); the 12-05 experiment scripts use `/workspace/models/embed-zs/.venv/bin/python` (model2vec).
- Viewer :18766 "Needs you" = blocks whose text starts `NEEDS YOU`; `WAITING` shows as Waiting; other blocks as finished without passing.
- Replies to the owner: short, plain, result first, asks last.

## Older text that can mislead (apply the stricter rule)
- MM3: CLAUDE.md names local Clef and hosted Jev; hosted costs money, so it needs the owner's yes. Python: services use the kev venv (CLAUDE.md); the 12-05 experiment scripts need the embed-zs venv.
- Older memory notes granting hosted Jev (11-11) or GPU jobs (11-20) and `loop_permissions.json` "free to run" page edits do not override "Owner only" above.
- `.ledger/AGENTS.md` note rules still apply; its main-loop sentence (run_round, playbook 16) and `cp.mjs ready` are not how work is picked here.
- The 12-03 plan files carry a "PLAN ONLY / HOLD D57" header from before D58-D67.
- session_start's AUDIT FLAGS, PAGES and HOSTED SPEND lines are information, not tasks.

## Findings (all agreement with Clef, not accuracy)
- CPU router: the no-answers-only setting is inside tolerance (L2457) but removes 0 of 17 Clef requests (F-0134); on full text it passes only at about 8% of questions answered (F-0138).
- Tools plus router: 76.7% of 180 outputs inside, worst 1.383, fails (L3271). Per key on 1,736 stories: of 129 keys with enough examples, 22 have a tool and 0 of those reach TPR .95 / FPR .0025; 107 have no tool; round verdict FAIL (L3300, L3305).
- Key student: first version macro AP 0.424 over 7 keys (F-0139); 855 more stories gave 0.425 to 0.491 (beyond noise, N-0061); further stories (0.491 to 0.518) and a context encoder (0.485 to 0.512) not beyond noise (outcomes R-0243, R-0244 in ledger/ledger.jsonl); 0 of 7 keys meet the target. Offline count correction fails (worst 8.36, R-0242).
- Step 3 (trusted reference) is NOT MET; 0 of 16 keys have exact public truth (N-0056) and the owner has ruled out human raters. That nothing else can meet its bar is the 3-voter team's and the agent's conclusion (N-0067), not an owner statement.
- Repeat store: log and independent G4 reader agree on 0 of 8 counters; definitions differ (L3338).
- 18 proven items with changed evidence files still hold; F-0016 corrected (evidence-hygiene.md).
- 119 of S08b's extra training stories match frozen test titles (N-0063, N-0064): do not score those students on those sets.

## Open owner questions (NOT answered; recommendations are the agent's)
1. A separate "fidelity to Clef" track with pass bars set beforehand, for method steps 5 offline, 9, 10, 11 (step3-proposal.md; 2 of 3 voters yes; not on the viewer).
2. T182 north-star sentence and layer names (recommended: the recorded goal sentence; Pulse, Area, Understanding).
3. T152: what should a correct Domain (top-level subject) answer be judged against? Head vs public human labels 0.424 (L2724), bar 0.90, raters ruled out. Agent's own recommendation, not a vote: those public labels, scoring only, bar kept.
4. T195 live-code change for the repeat store (recommended: not yet; agree counter definitions on copies first).
5. T176: approve the R7 wording and the ledger_split READINGS text shown to readers. T179: three page questions (which flow is off; where sub-concepts should come from; park round C2, yes or no). Material: `_remove/view-pack-2026-12-05/index.html`.
Also: push of the local commits on `pipeline-integration` (not pushed).

## Next
Owner said "Go." (2026-12-05 chat) to a breakdown of why the CPU reader misses. That was not an answer to the fidelity-track question. Done after it: MISS1 (N-0075: Clef reworded misses the per-key rate target on 7 of 7 keys; student fits training 0.955 vs 0.518 held out; unseen text is not it) and S05b (calibrated-sum and PACC daily counts pass the offline 8-key replay, but controls without the student pass too; not a working reader). S05f (forward in time) FAILED its pre-written pass line (R-0253): calibrated-sum daily count error 3.72 vs 3.45 for the training rate. S05g: at equal training size, held-out average precision on later days is 0.371 with random splits vs 0.224 split by date (N-0078). S08e: same-event grouping lowers macro-7 only 0.490 to 0.465 (matched control; R-0256 wrong), so it does not explain much of the later-days drop. S08f: new outlets do not explain it either (0.229 seen vs 0.230 unseen, random 0.371); blind check of S08e and S08f: figures match; wording corrected in the World Engine note after N-0081. CORRECTION: 750 Clef-labelled stories dated 10-29..11-05 are on disk (clef-q4km-ext.jsonl), so the 'label 2,000' GPU ask is withdrawn for now. S10f: still improving at 610 earlier stories. S05h PASSED its pre-written line (R-0260): daily count error 1.39 vs 2.14 for the training rate on those 750 (not yet a tolerance pass). S05h check: reproduces (counts cover 709 stories, N-0085). S05i FAILED (R-0262): engine replay worst ratio 3.29 vs prevalence 3.35; exact counts pass even with random story choice. INV done (label-inventory.md: only clef-q4km and clef-q4km-ext are dated full 328-question files among those searched). Blind check of S10f and S05i: figures match; headlines corrected in a later World Engine note (story choice matters too, cause unknown). S05j: adding 392 recent stories: average precision 0.389 to 0.435, replay worst ratio 2.66 to 2.53, not inside tolerance; daily-count line stopped after three forward misses (S05f, S05i, S05j). Open: owner choice on the next lever (many more dated Clef labels needs the GPU; or the fidelity track; or stop the 8-key student). Nothing startable: report once, hourly loop.

OWNER D69 (research L3344, open it): goal restated as a local, CPU, real-time, non-agentic reader through the BitMob tool/model structure, data stays local; 'Clef reads less' is not a priority; move the migration. Plan: `integration-2026-12-05/fable-team/migration-path.md` (queue ZMS, WHO, RCP). The older text above about S05j, the Fable review question and its options is superseded as to what is next. Dropped from the front: skip gate, CPU-first-Clef-checks, fidelity track, more 8-key student variants, GPU labelling, Kaggle. Drift rule: a side question never becomes the loop's waiting state; every migration run reports a zero-model-calls arm and time per story.

## Do not pull in
`knowledge_pipeline/projects/world-state/runs/pulse/next_steps.json` (11-13 list), the playbook 16 main loop and `kit/live/round_cards`, older GO blocks (HOLD D57, "Next a-f" page work), stale-page rebuilds (page changes need the owner), `integration-2026-12-03/keep-moving-plan.md` and `fable-team-and-loop.md` (superseded).
