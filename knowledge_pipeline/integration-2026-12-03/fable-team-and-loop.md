# Fable team and loop (2026-12-04)

Written by `[F]` (Fable, effort digit unknown: `settings.json` has no `effortLevel`) at the owner's ask: "have Fable construct a sonnet team ... create a loop ... use haiku and mm3 ... parallel work if it helps". Design only. The main Sonnet session launches the lanes and runs the loop. Ids: `L####` = research ledger line (`knowledge_pipeline/.ledger/ledger.jsonl`); `F-`, `S-`, `C-`, `N-`, `T-00xx` = World Engine ledger (`node tools/ledger.mjs show <id>`). Facts are from `keep-moving-plan.md`, `GO.md`, `decision-3-brief.md`, the Haiku fact pack, and the ledger items I opened (F-0134, F-0135, N-0054, S-0003, C-0011, L3092, L3186-L3187). I did not re-verify the fact pack rows marked UNVERIFIED.

## 1. End state: "through the entire process" as checkable items

Honest headline: none of the three lines can be finished without the owner. What can be finished now is the evidence that makes each owner answer short, plus every round that runs on copies.

| # | Item | Check | Status |
|---|---|---|---|
| E1 | Engine results of 11-13 to 12-04 are in the World Engine ledger (router L2457, L2566, L2568 back-filed with refs) | `ledger board` shows them; each has a pinned file | reachable-now |
| E2 | Step 3 truth map: per priority key (16), every open-licence public set, on disk or not, with licence and fit; N-0054 independently checked | table file + Haiku recount + MM3 id | reachable-now |
| E3 | Key-level CPU student on Step 2 labels (C-0011 route, method row 8), scored against Clef only, labelled "agreement, not accuracy" | prediction scored in ledger | reachable-now (CPU) |
| E4 | CPU reader on full article text, same router settings, same tolerance (d), no new bar | replay file; R-id scored | reachable-now if a like-for-like story set exists (design first) |
| E5 | Step 3 closed (S-0003) | reference set exists per method section 4 | needs-owner: ask 2. As written it requires human raters, which are banned |
| E6 | Steps 4, 5, 11 (re-score on reference, corrected counts, student comparison) | per method | needs-owner: ask 2 (they inherit Step 3), plus the engine-change yes for step 5 |
| E7 | Steps 6-10 run on Clef labels (flags, positive hunt, student, thresholds, curve) | per method | 8-10 reachable-now on CPU; 6-7 re-ask Clef on the GPU: ask 4 |
| E8 | Step 12 drift monitor live | daily slice runs | needs-owner: live pipeline change, GPU (ask 4) |
| E9 | Engine reads from the CPU reader | engine page shows it | needs-owner: ask 1 (what it is judged on), engine change, live change |
| I1 | Rounds runnable on copies are run and checked: I6 fwd4 census, I7, I8 rehearsal, I10a | each has prediction, score, Haiku + MM3 line | reachable-now (I6 only if no sealed file is overwritten) |
| I2 | Close packets for T183, T184, T187, T188: one page each, the exact command to run on a yes | files exist, Haiku-checked | reachable-now |
| I3 | Failed rounds stay failed: I1b (52.0% vs floor 50%), I10b (72.7%), I10c grid, I6 two misses | ledger unchanged; successors get new ids and a pre-registered rule | reachable-now (pre-registration only) |
| I4 | I-pre, I2 final list, I3a apply, I3b-d final, I9, I11a release, I11b | ledger | needs-owner: ask 5 (shape, words), ask 4 (tool change, restart, takeover), release is the owner's word |
| I5 | I4 tool arm, I5 | scored against the owner's rule | needs-owner: ask 1. No bar before that (L2446) |
| K1 | Decision evidence for the page: T180 options a, b, c scored offline against one pre-registered bar, on copies | one results file, three scores | reachable-now only if ask 4 confirms D58 covers it; else needs-owner |
| K2 | Knowledge area shows concepts, sub-concepts and further layers, new versus stored | owner looks at the page | needs-owner: ask 3, page change, 00.1 edit, commit |

## 2. Sonnet team: three lanes

Common to all lanes (paste under each brief):
- You are one of three parallel lanes. You are Sonnet; label your work `[S?]` or the digit you were launched with. You launch no agents. The main session runs the Haiku and MM3 checks on your claims.
- Two phases. Phase 1: read, then return a PROPOSAL (per job: one change, exact command, output folder, prediction with a range and why, cap in minutes). Stop. Phase 2 starts only when the main session answers "go" with the ledger ids of your recorded predictions.
- You never write either ledger, GO.md, CLAUDE.md, any page, any service file, the kit, or anything under `data/`. You never run `rm`, `git add/commit/push`, `mm3hosted`, the default MCP mm3 route, any hosted call, any GPU job (`CUDA_VISIBLE_DEVICES=` empty, `WORLD_GPU=0`), `./service.sh`, or a kill of a PID you did not start and verify. You never touch :18770.
- Every job: at most 50 minutes, launched with `timeout 3000`, PID noted. Outputs go only to a new folder with your lane prefix. Never overwrite an existing file; if the target exists, stop and report.
- You do not set, move or reinterpret a bar. A miss is reported as a miss.
- Report format (at most 25 lines): DONE (file, command, number, denominator) / MISS / NOT RUN (why) / CLAIMS TO CHECK (each one sentence, one file, one command) / LEDGER LINES PROPOSED (text only) / OWNER-ONLY items found.

### Lane ENG (engine, method steps 3 and 8)
- Goal: make Step 3 answerable and test the CPU reader like for like.
- Read: `CLAUDE.md`; `docs/research/2026-10-18 Fable method.md` rows 3, 4, 8 and section 4; `node tools/ledger.mjs show` S-0003, C-0011, C-0009, C-0010, F-0020, F-0134, F-0135, N-0054; `decision-3-brief.md`; `probes/world-engine/step2_labels.py`; `knowledge_pipeline/projects/world-state/p0a_router_tolerance_d.py`.
- Jobs: (a) truth map for the 16 keys: redo N-0054 without reading its counts first; add public sets not on disk by name, licence and the text they cover; free and open licences only; no download. (b) Like-for-like design: count stories that have both a Clef read and body text (`newsreader` queue, read-only); say whether a full-text replay under tolerance (d) is possible and on how many stories; run it only if the count is at least the 880 used before, else report NOT RUN. (c) Key-level student per C-0011 on Step 2 labels: positives per key first; train on CPU only if the proposal survives phase 1.
- Allowed writes: `knowledge_pipeline/integration-2026-12-03/lanes/eng/` and new folders `knowledge_pipeline/projects/world-state/runs/pulse/eng-*/`. New scripts only in `lanes/eng/`.
- Done check: truth-map table has 16 rows, each with a source path or URL and a licence; every count has a command.
- Never: call a Clef agreement score accuracy; propose a pass rule; train on MAVEN-FACT, CheckThat or MN-DS.
- Budget: 150k tokens per wave, launch `[S3]` (correctness-sensitive).

### Lane INT (integration rounds on copies)
- Goal: finish every round that needs no owner word, and make each owner yes a one-command close.
- Read: `plan/ledger-task-list.yaml` (I6, I7, I8, I10a, I1b), `evidence/round-readiness.md`, `evidence/conversion-monitor/` logs, research ledger L3092-L3187, `plan/cut-over-runbook.md` section 8.
- Jobs: (a) I7 and I8 sighting-store rehearsal on copies. (b) I6 census for fwd4 only if it reads existing outputs; rebuilding sealed files is the abandon rule, report NOT RUN. (c) I10a if its yaml entry names no owner step. (d) Close packets for T183, T184, T187, T188: criteria met or not with line ids, the one command for the main session, what the owner must say. (e) Text of a pre-registration for an I1b successor: row choice fixed before any count is looked at; new task id, the old FAIL stands.
- Allowed writes: `lanes/int/` and new folders `runs/pulse/int-*/`; ledger copies only inside `lanes/int/copies/`.
- Dry-run rule: a job that compares ledger hashes must be named DRYRUN in the proposal. The main session freezes all ledger writes while it runs.
- Done check: each packet lists its criteria as met / not met with a line id; real ledger sha256 identical before and after every job (print both).
- Never: apply the I3a patch, restart the viewer, run `cp.mjs` with a writing verb, run `cp.mjs release`, design a new I10b checker on the same labels.
- Budget: 150k tokens per wave, launch `[S2]`.

### Lane KN (knowledge decision evidence; starts in wave 2, and only if ask 4 is answered or the main session records why D58 covers it)
- Goal: give the owner scored options, not a changed page.
- Read: `GO.md` lines 25-59, L3037, L3043, L3054, L3055, `_remove/knowledge-viz-plan/consensus-digest-2026-12-03.md`, `simulation/check-developments.py`.
- Jobs: (a) T180 options a, b, c scored against one bar registered before any is run, on windows 101 and 102, own server on port 18771 started and stopped by verified PID. (b) One-page context brief for ask 3: what the first screen shows today, measured (words, timings), and the five candidate sub-concept sources with what each would cost. No recommendation tilt.
- Allowed writes: `lanes/kn/`, new folders `runs/pulse/kn-*/`, `/workspace/_remove/kn-*/`.
- Never: edit `demo/`, `simulation/` code, `areas.json`, 00.1, any listed page; publish anything; open the owner's browser; pick a, b or c.
- Budget: 120k tokens per wave, launch `[S3]`.

## 3. Wave plan

Wave 1 (today, two lanes in parallel: ENG and INT):
1. Main session states the cost before launch: 2 Sonnet lanes, 2 phases each, about 300k tokens, plus up to 8 Haiku checks.
2. Main session, alone, back-files E1 in the World Engine ledger (no lane running a DRYRUN).
3. Launch ENG phase 1 and INT phase 1 in one message. Yield.
4. Record their predictions (ENG in the World Engine ledger under S-0003, C-0011, T-0009; INT in the research ledger under T194-T198). Reply "go" with the ids.
5. Phase 2 runs. INT DRYRUN jobs run in a declared window with ledger writes frozen.
6. Checks (section 4, step 6). Score. Park what failed twice.

Wave 2 (depends on wave 1 results): ENG runs the full-text replay and the key-level student if phase 1 showed they are possible; INT finishes packets and the I1b successor text; KN starts if permitted. Wave 2 does not start if wave 1 produced no new checked fact.

Wave 3 (each part waits on its ask): ask 5 answered: I-pre, regenerate carry list, I2 final, I3d final. Ask 4 answered: I3a apply, T184 close, GPU jobs for steps 6-7. Ask 1 answered: I4 tool arm, I5, then I9. Ask 2 answered: Step 3 build, steps 4, 5, 11. Ask 3 answered: page work from GO.md "Next" a-f. Last: I11a (owner's word), I11b, step 12.

## 4. Loop: tick procedure for the main session

Open each tick with the status header and its own shortcode. Then, in order:
1. Owner answer present? Write it to the right ledger as the owner's words, quoted, before anything else. Release only what those words cover.
2. Budget check (step 12 below). Over: go to END.
3. Collect lane reports. Verify each DONE by opening the file or re-running the count. A report is a claim, not a fact.
4. Single writer: only the main session writes ledgers, and only in this step and step 7. One ledger command at a time, never in a background job, never while a DRYRUN is in flight. Queue lines in `lanes/pending-ledger.txt` (main session's file) during a freeze.
5. Prediction before run: no "go" to a lane until its prediction is in the ledger with a range. Engine work: `ledger.mjs predict` with `--authorised-by method:N` or a decision id. Research work: the card fields of `kit/live/run_round.py`.
6. Check before closing, for every claim: one Haiku `[H1]` with a self-contained prompt (file, command, the question; not the expected number), then one local MM3 run via `tools/mm3local` after `mm3 agent probe` (narrow yes/no questions on the file, a "none fits" option). Cite the MM3 id. Both agree: close. Split: record the split as it is, the item stays unproven and open, route it to its step. Never pick a side. Note: MM3-0887 to 0890 on plan-level text all failed or split, so ask MM3 about files and numbers, not about plans.
7. Score the prediction (right, wrong, with the actual). Wrong predictions are recorded, not explained away.
8. Doubt procedure (any challenge from the owner, a lane, Haiku or MM3): (a) write the doubt as one sentence that a file and a command can prove false; (b) record a prediction on it; (c) Haiku recomputes from the pinned file, blind to the claimed value; (d) local MM3 on the same file with three angles; (e) record the outcome; if the earlier claim was wrong, write a correction line that names the line it supersedes. A doubt with no possible file check goes to the owner list, not to a model vote.
9. Failure handling: a job that fails, or a claim that fails its check, gets one changed retry with a new prediction. Second failure: park it with the two ids, do not try a third variant, do not lower or reword the bar, do not re-run on the same data until it passes.
10. Next work: start the top free item whose dependencies are met; idle lanes get the next job by SendMessage (keeps their context). No lane works a file another lane owns.
11. Wake: Yield while agents run. With a timed job running, wake at the delay from `next_delay.py` (mean of the last 10 job durations times 1.3), never past the 60 minute cap; check the PID first on waking. Nothing running and nothing free: do not poll.
12. Hard stop per day (my proposal; no owner number exists): at most 2 waves, 8 Sonnet lane turns, 16 Haiku checks, 0 USD hosted, 0 GPU minutes. Whichever limit is hit first ends the day, even mid-queue. The owner can replace these numbers.
13. Asks: never one at a time. Collect OWNER-ONLY items; send one batched NEEDS YOU when the free queue is empty or at the day stop. No re-ask within 24 hours. Each ask comes with its context brief.
14. END the loop when: every reachable-now row of section 1 is done or parked twice, or the day stop is hit, or a tick finds a rule conflict it cannot settle from a recorded decision. On END: update GO.md top block (main session only), write the state to both ledgers, send the batched asks, and stay armed only to handle an owner answer. No commit.

## 5. Owner asks (five, open-ended)

1. What should the CPU reading be judged on, and what would make it worth using? Context: the one router setting inside tolerance (d) removes 0 of 17 Clef requests per story (F-0134), so it passes and saves no GPU. Unlocks: I4 tool arm, I5, I9, E9.
2. Step 3 needs a trusted reference and human raters are banned; for keys with no public set, what should count as truth? Unlocks: S-0003 and steps 4, 5, 11. Brief: the ENG truth map.
3. Knowledge page: what should you see first, where is the flow off, what is a sub-concept? Unlocks: K2, T179, T180.
4. What may run without asking? In your words. Covers: whether D58 (an agent's reading, L3092) is right and whether it reaches knowledge evidence work; GPU on the 5090 (grant L2752 against the older list); applying the I3a patch and restarting the ledger viewer; the T184 takeover; a daily token limit for this loop. Unlocks: I3a, T184, steps 6-7, lane KN.
5. Ledger shape and the north-star sentence and layer names, in your words. Unlocks: I-pre, I2, I3b-d, I11a.
Not asked: T178, T176, T171, T175 keep their recorded defaults as PROVISIONAL. T177 stays at 2.5 USD with a yes per hosted round (L3037 V6); the loop spends nothing hosted.

## 6. Where I disagree with the current plan

1. The passing router setting is not progress toward the goal. It is inside tolerance and removes no Clef request (F-0134). More router anatomy (queue item 2, now F-0135) will not change that. The GPU saving needs either regrouped requests (readings unchecked, F-0109 warns they shift) or a CPU reader on the full text. The queue should lead with those.
2. Step 3 is treated as one stuck step. It blocks steps 4, 5 and 11 too, so the method cannot be completed "as written" at all under the no-raters rule. That is an owner decision about the method, not a recon task, and N-0054 (one unchecked helper, on-disk sets only) is too thin a basis to ask it on.
3. D58 carries too much. It is an agent's reading of two owner sentences, and most of today's work rests on it. It should be confirmed once, in the owner's words, before the loop widens.
4. Too many asks. Five questions, two yes/no items and four "also open" tasks is a dozen decisions. Defaults that are already recorded should stand without a question.
5. The loop rule has no budget stop, no end condition, no single writer and no rule for parallel work. Those are the failure modes the owner has already paid for.
6. Successor rounds are a risk to "never lower a failed bar". A new I10b checker or I1b row choice tried on the same data until it passes is the same bar lowered by another route. Pre-register before looking, or leave the FAIL as the result.
7. Ledger switch-over rehearsals (I2, I3d) have had four dry runs before the shape is chosen. No more runs until ask 5; the remaining work there is the close packet.
8. "The entire process" will not complete in this loop. The honest target for the loop is: all copy-safe rounds done, five asks with evidence attached, and nothing waiting on a question the files could answer.
