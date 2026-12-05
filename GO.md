# GO: current handoff (rewritten 2026-12-05 by [S2], owner D67)

This file is the only handoff. Older handoffs are in `knowledge_pipeline/GO-history-*.md`: do not read or act on them unless the owner asks.

## Goal
Run the World Engine (`probes/world-engine/`) on a CPU reader instead of Clef on the GPU, errors inside the Step 1 tolerance (World Engine F-0020, D-0004). See CLAUDE.md.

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
- D61: consensus + goal-aligned + good practice + small blast radius + evidence = yes, no sign-off. Under it (agent reading, L3241) later method steps may run on CPU on copies as agreement with Clef, closing no step. Bring the owner only blast-radius concerns (also World Engine D-0006).
- D66: commit when asked; keep working with good decisions, best practice, data, following the original Fable plan.
- Owner only: money or hosted calls, local GPU, deleting data, commit/push/publish, contract release, live engine switch or live pipeline code, human raters (banned), editing 00.1, restarting the bench :18770.
- Open conflict, apply the stricter: `kit/live/loop_permissions.json` holds an old 5090 grant (L2752); later records require a yes for GPU.

## Cadence
- Label every model action ([S2] style, see ~/.claude/CLAUDE.md). Builders Sonnet, checks blind Haiku plus local MM3 (`tools/mm3local` only; use per-question answers, ignore its overall gate line). Fable only if the owner names it.
- At most 3 builders at once, one CPU-heavy. Helper budget 600k tokens a day from 2026-12-06 (D62 lifted it for 12-05 only, which ran about 5 million). Say the estimate before launching.
- Prediction in the ledger before a run, score after; wrong stays wrong; never move a bar after results; failed rounds stay failed.
- Only the main session writes ledgers. World Engine: `node tools/ledger.mjs`. Research: `cd knowledge_pipeline/.ledger && node cp.mjs`. Rehearse multi-line research-ledger changes on a copy first. Taking over a task of an earlier session label: only to close or park answered work, under D44 (L2327), `block` then `start`.
- No unattended job over 1 hour; CPU only (`CUDA_VISIBLE_DEVICES= WORLD_GPU=0`), engine python `/workspace/models/embed-zs/.venv/bin/python`, `WE_RULES=rules_v2`.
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
- Step 3 (trusted reference) is NOT MET and cannot be met without raters; 0 of 16 keys have exact public truth (N-0056, N-0067).
- Repeat store: log and independent G4 reader agree on 0 of 8 counters; definitions differ (L3338).
- 18 proven items with changed evidence files still hold; F-0016 corrected (evidence-hygiene.md).
- 119 of S08b's extra training stories match frozen test titles (N-0063, N-0064): do not score those students on those sets.

## Open owner questions (NOT answered; recommendations are the agent's)
1. A separate "fidelity to Clef" track with pass bars set beforehand, for method steps 5 offline, 9, 10, 11 (step3-proposal.md; 2 of 3 voters yes; not on the viewer).
2. T182 north-star sentence and layer names (recommended: the recorded goal sentence; Pulse, Area, Understanding).
3. T152 what judges a correct topic answer (recommended: public human labels, scoring only, bar 0.90 kept).
4. T195 live-code change for the repeat store (recommended: not yet; agree counter definitions on copies first).
5. T176, T179: owner views `_remove/view-pack-2026-12-05/index.html`.
Also: push of the local commits on `pipeline-integration` (not pushed).

## Next
Run `python3 knowledge_pipeline/integration-2026-12-05/next_item.py --all` and take items in order (ready now: PIN, CDEF, STEPREC).
- PIN: follow `integration-2026-12-05/evidence-hygiene.md` Steps A to C (F-0016 edit already done). Copies go in `data/ledger-pins/` (git-ignored; never commit them, they hold article text). Add evidence only; no unprove, no edit of old evidence. Prove each copy by its sha. Log to `integration-2026-12-05/pin-log.md`.
- CDEF: inputs `projects/world-state/runs/pulse/q-t195-copy/` and `integration-2026-12-05/scripts/t195_sighting_independent.py` (its docstring holds the G4 definitions); 8 disagreements = 4 counters x 2 windows (L3338). Output `integration-2026-12-05/counter-definitions.md` plus one research note on T195; do not change T195's NEEDS YOU block or any live file.
- STEPREC: World Engine `add note` only (no step items, no new S- ids, nothing proven or closed), one per method step 5, 6, 8, 9, 10, 11, `--ref S-0003`, title "Method step N work: agreement with Clef only, closes nothing", body: what ran, its R-/N- ids, and the method row quoted. Index in `integration-2026-12-05/step-records.md`. If an owner answer arrives, record it verbatim first, then release only what it covers. If nothing is startable: say so, list the open questions once, and keep the hourly loop armed.

## Do not pull in
`knowledge_pipeline/projects/world-state/runs/pulse/next_steps.json` (11-13 list), the playbook 16 main loop and `kit/live/round_cards`, older GO blocks (HOLD D57, "Next a-f" page work), stale-page rebuilds (page changes need the owner), `integration-2026-12-03/keep-moving-plan.md` and `fable-team-and-loop.md` (superseded).
