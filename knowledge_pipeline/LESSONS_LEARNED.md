# Lessons learned (intake only)

One line per lesson that is not yet in the playbook or `agentic/`. When it is placed, delete the line. Rules for where things go: `README.md`, "Where new guidance goes". Keep this file under 10 lines.

Waiting to be placed:

- Check the checks: plant bugs mechanically (operator and constant swaps) and see what catches them. v2 on alpha() / pair_stats() (28 / 51 bugs): independent reference implementation with exact-digit compare 93 / 100 percent, hand fixtures with boundary cases 96 / 88, Lean-computed oracle (2 coders only) 79 / 90, all three together 100 / 100; MM3 reading the code caught 1 of 10 (v1 sample). Exact rounding ties need a rule or clean code fails. Use fixtures + independent reference + boundary cases; Lean for certified expected values and proofs; MM3 for spec-level questions. Caveat: I wrote the references too, so a shared misreading would not show. Evidence: ledger L520 to L525, runs/pulse/replication_FO_v2.json.

Placed on 2026-10-29: account and workspace checks, `ant` and vault gotchas -> `playbook/08` and `agentic/skills/cpu-model-factory/SKILL.md` rule 10. Noise, operating point and scoring unit were already in the kit (M8, ch06, ch10).

2026-11-04, ledger accuracy (owner correction): I wrote "baseline" and "new best" in ledger notes L624-L645 against a distilled leaf head (story 0.906, topic 0.786) when the registered v6b-student already scored 0.919 / 0.79 end to end, so 15 rounds looked like gains and were not. Rule: before any comparison, read the baseline from the registered version's own score file (score_end2end.py output) and cite the file in the note; name the model ("registered v6b-student", "distilled leaf head"), never just "baseline". When a claim turns out wrong, append a correction that names every earlier note it supersedes (done in L652, L653). A gain inside the baseline's 95% interval, or inside run-to-run spread (+-0.03 on presence alpha), is not a gain.

2026-11-04, error classes in my own claims (ledger error register): C1 wrong comparator, C2 unchecked arithmetic, C3 over-reading one comparison or picking on the eval items, C4 untested assumption in a forecast, C5 wrong object (a bar from another spec), C6 record not read, C7 goal drift, C8 code and run bugs. Controls: `kit/live/note_guard.py "<note text>"` before `cp.mjs note` (catches comparison words with no cited source, hedged figures, absolutes without scope, Ready verdicts without the rule; measured: 6 of 8 known-bad notes caught, 22 of 48 others flagged); Lean for any rule-and-count claim; a pilot before any forecast that depends on a yield; read GO.md Findings and grep the ledger before proposing a round; restate the goal in every owner ask; 20-item smoke run before long runs.

- 2026-11-05, gates and goal (owner corrections, ledger L936-L939): G0 normalise is the contract of what any source becomes (identity, time, provenance, title, description, snapshot, body, segments), not cleaning statistics; a long source is a parent record plus segments, never one dumped body. Name a gate only after reading `playbook/00` (its G2 is role extraction, not topic clustering). The Pulse ask is targeted per-field CPU classifiers, not a Clef replacement for the engine (C7 goal drift). No line-length caps or forced wrapping in any page.

- 2026-11-08, how to run the loop (owner, ledger L1139): a loop has a plan and a definition of done, and learns along the way. Do not react to every finding by making it a task. A failure gets a recorded reason; it is fixed only if it blocks the lap. The early stage is getting through the process once; the loop is improved after it has run. Overreacting and turning everything into a task stops momentum.
- 2026-11-08, why things failed in the first lap (recorded, no new tasks): (1) an lbfgs fit of the 49-topic sparse head ran over 28 minutes; SGD fit it in 9 s (round 1). (2) scikit-learn predict_proba on one sparse row took 1.5 s against 0.08 ms for the same sums as a matrix product; the first wiring check was 21 times slower (L1136). (3) boilerplate strip matches whole lines and the labelled texts have no line breaks, so it changed 0 of 36,092 texts (L1133). (4) `--dry-run` of run_round.py still runs the command; a prediction must be written by hand first. (5) I called tools unused without reading extract.py; boilerplate strip and link capture did run in harvest (L1130).
- 2026-11-08, found by the first-lap exit check (recorded, not a task): the live decider answers only the topic field; field_table.json gives story type, change, size and traits marker 0 (not admitted), although story type passed its ready rule on the sealed set (L771). At threshold 700 it withholds 39.4% of topic answers that are still 73.5% right against human labels (runs/harvest/toolchain_measure/decider_threshold.json). CORRECTION (2026-11-08, ledger L1160): the non-admission is by design, not out of date. field_table.json marks story type, change, size and traits as not admitted because their contracts are not confirmed and, for story type, the outside judge (CheckThat) scores fact versus opinion, not our four types. Admitting them is the owner's decision. Only the topic threshold is a free setting.
- 2026-11-08, first lap complete (ledger L1157): each of the six loop steps ran once on real data with a recorded result. Evidence pool 20,000 articles in 243 s; span rules and sparse heads wired behind a switch; 1,000 gist labels by session-token agents (topic 0.830 and story 0.940 agreement with full-text labels on 100); sparse-head refit with the new rows changed nothing measurable (topic 0.754 against 0.755), as predicted; whole chain 0.795 topic on human labels. What the lap showed: the chain's value is speed and coverage, not a score gain; the decider threshold and story-type admission are out of date; the pool sample leans to entertainment (30.6 percent against 14.6 percent) and holds almost no conditions (1.6 percent).
- 2026-11-08, parallel agents: give each agent its own scratch subfolder. Five labelling agents wrote files with the same names (p0.py ...) in one scratch folder and overwrote each other; the id match against each batch's own input caught nothing wrong, but the collision cost redone work.
- 2026-11-08, page honesty (owner, ledger L1158): a page that turns solid green for 'done' signals success the results may not show. Colour by outcome (worked, ran with no change, ran and a prediction missed, waiting), lead with a plain headline, keep file paths out of the main columns, and wrap text. The fake-DOM test had silently skipped the page's init (no document.addEventListener), so an untested block looked tested; check that a new block's text appears in the test output.
- 2026-11-08, silent edits (ledger L1180): several edits to gates_heads.py used a string replace that matched nothing and changed nothing, so the Reading gates rounds table lacked R5, M1, M3 and the base-rate row while I reported them on the page. Rule: every scripted edit asserts that its pattern was found, and after a page rebuild read the rendered ids back (rounds, decisions, statuses) before saying it is on the page.
- 2026-11-08, formats (ledger L1238): a record written for one reader must be checked against every reader. 16 Live-history records had millisecond times and crashed tools/hw.py (kp-status.sh); run ./kp-status.sh --once after writing history. Never run kp-status.sh without --once from a tool call: it loops.
- 2026-11-09: never pipe note_guard.py into tail before '&&' (the pipe hides its exit code); cp.mjs step takes the step NUMBER (step T49 --who S2 1), not the text. Cost: three void step lines and one note past the guard (L1244-L1250, T49).

## 2026-11-09 and 10 (loop session)
- **Smoke-test the save step.** T73 stage 1 lost 22 minutes of work because the result file was written last and failed (numpy integers in JSON). Run every new script on 5 items through to its output file before the full run. Add switches for item count and output folder for this.
- **One owner of a row's end.** Do not put a process id on a heartbeat row if the script closes the row itself: the poller marks any row whose process ends without a finish call as failed, which made a finished T72 run look failed.
- **A hung or silent job needs its own watcher.** A job nobody watches is only caught after the overdue grace (10 min). The health loop (`kit/live/health.py`) flags it; a watcher closes it within seconds.
- **Sealed set: one read, and look for degenerate outputs first.** The T37 composed row fell back to "predict every item yes" (threshold -1) and used up the sealed read. Check the chosen threshold and the number of yes calls on dev before reading sealed.
- **Check the n.** Duplicate ids in an items file made n larger than the label count (T71); compare n with the gold file before trusting an interval.
- **A decision field with no defect named is not a finding.** MM3 severity came back above "low" at p 0.34 on two code reviews with no failing question; report it as unsure, do not drill it, and do not claim the gate passed.
- **Say what the key mixes.** Entity keys that fall back to text keys for unmapped phrases lower the match rate (T73); a union rule is the fair comparison, and it must be labelled post-hoc.
- **Display words must match the state.** "running" hard-coded after every row hid that Kaggle rows were queued; a flat 10-minute stale rule flagged finished and always-on rows. Each row now states how often it should report.
- 2026-11-10: size a chain's cap from the measured time per arm times the number of arms times 1.5, and close the heartbeat row from an EXIT trap, not at the end of the script. T81's 55 minute cap killed its last arm and left the row saying running.
- 2026-11-10: select among many arms on one file and report on another (T81); the embedder and term text did not move the ontology mapping, so test cheap levers before building around them, and name the miss-case that points at the real limit.

## 2026-11-10 — a runner's heartbeat row had no state, so health said "nothing running" during a live job
- Runners T82b and T83 called `heartbeat.beat(job, progress=..., last="running")` with no `state`, `where` or `every_s`. The row never counted as running, the health line said NOTHING RUNNING, and the owner read it as hung.
- Rule: a runner's first beat sets `state="running"`, `where`, `every_s`, `why`, `success`. After launch, read `health.py`; it must say WORKING and name the job.

## Working loop, first round (2026-11-10, moved here from playbook ch16 section 13)

| What happened | Cause | Rule / check |
|---|---|---|
| T73 stage 1 lost 22 minutes | Result save failed on numpy integers | Smoke test to the output file (section 4) |
| Finished T72 recorded as failed | A pid on a row that closes itself | One owner of a row's end (section 8) |
| A crashed job unnoticed for 10 minutes | Nobody watched the process | Watcher plus the health check (sections 8, 9) |
| The T37 composed row predicted every item yes | Threshold search fell back to -1, sealed read spent | Degenerate check on dev before the sealed read (section 7) |
| Interval too tight | Duplicate ids inflated n | Compare n with the gold count (section 7) |
| Two MM3 severity answers above "low" at p 0.34 | A decision field with no defect named | Report as unsure; do not drill; do not claim the gate passed |
| Entity keys scored below text keys | A key that mixed entity and text forms | State what the key mixes; compare with a union rule, labelled post-hoc |
| "running" printed next to queued rows; finished rows flagged stale | Hard-coded word; one flat 10-minute rule | Each row states its own update promise (section 8) |
| A prediction note claimed an audit edit that had not applied | The edit failed silently | After an edit, read back one value before writing the note |
| A 10-arm chain was killed by its own cap and its row stayed 'running' | The cap was a guess (55 min against about 60 needed) and the row was closed only at the script's end | Cap = measured time per arm x arms x 1.5; close the row from an EXIT trap |
| A bigger embedder and richer term text were expected to lift the mapping (T81) and did not | The forecast assumed the embedder was the limit | When a lever is cheap to test, test it before building around it; write the miss-case that names the other limit (ontology granularity) |
| Tasks closed from old work looked like current work | Done without an acceptance check | Close as "finished, not passed" when the bar was not shown met |

## 2026-11-10 — run_round.py --dry-run launched the real job
- The runner skipped only the ledger notes in a dry run and still ran the card command, so the T90 job started before its prediction note was written. It was caught within two minutes and the order was disclosed (L1666).
- Rule: a dry run validates the card and prints; it never runs the command. Fixed in run_round.py. Check a dry run with `ps` before trusting the word.

## 2026-11-10 — finished jobs stayed on the Live view as "done" rows
- Scripts and card commands ended with heartbeat.beat(state="done"), which keeps the row until the 24 hour prune. A job that ends calls heartbeat.finish(job, "done"|"failed"), which moves it to the history and removes the row; smoke runs call heartbeat.drop(job).
- Rule: first beat sets state running; last call is finish or drop, never a beat with a final state.

- 2026-11-12, a queued card sat unstarted for 40 minutes (T148-I): the dry-run printed a refusal ("GUARD BLOCKED THE NOTE: E2 hedged figure next to a rate or bar without saying computed or estimate") but I chained it with `| tail -1 && cp`, so the pipe hid the exit code and the card was queued anyway. Rule: check the exit code of `run_round.py --dry-run` (read $? or run it without a pipe) before copying a card into the queue, and when a card has not started after one poll, run `kit/live/backlog.py` once to read why. Cards that state a rate or bar must tag every approximate figure computed or estimate.

- 2026-11-12, owner decision put to the owner without the context to make it (L2442, withdrawn in L2446): I turned one chain of experiments (embedding-head router vs Clef on the dial path) into a closed yes/no question with three options, worded so one read as the obvious pick, while leaving out the BitMob tools, the other teachers (Jev, Sonnet), the other engine families, the outside-truth sets and the second goal statement in GO.md. Rule: before any owner decision, write a context brief first (every goal statement, every component and whether it was in the test, every reference and teacher, what the evidence covers and what it does not) and put the question open-ended; never ask for a yes on a bar derived from a partial pipeline; give each option its strongest case, in equal length.

- 2026-11-13, MM3 usage (owner review): write the MDL annotations fully so the run can be found later: uses as C4 chains (level:name with parent/child written flat, guessed parts end with ?), blast, touches, why, stage, change, risk, problem, plus kebab-case custom keys (ledger id, decision id, method step); name files in questions exactly as the where entries including the line range; one narrow judgment per question, no double negatives, one polarity per category; phrase the goal as the claim to prove; pin the model (jev-1.14.0, D-0011) in .mm3/config.yaml; a free doctor does not show the address calls use, mm3 config does; run mm3 config --load after editing config.yaml; log.jsonl is not read by agents unless the owner asks.

## 2026-11-20: a view of the pipeline starts from the full chain inventory
- **What happened:** the knowledge-raw page (v1, then v2) showed entities, claims and the decision. It hid most of what the live chain already extracts:
  - scan spot classes: attribution, quotes, negation, modality, events;
  - span rules;
  - change bundles;
  - the WordNet/IPTC mapping;
  - the embedding top-3;
  - read coverage.

  It also dropped 48 of 55 claims (unbound sides, pronoun subjects, speech verbs). The owner: "you dwarfed pretty much the whole point of the knowledge pipeline" (ledger L2787).
- **Rule:**
  - Any view, page or summary of the pipeline is built from the stage list in live_trace.py, plus the BitMob heads table. Every stage output appears, or is listed as "not shown, because ...".
  - A completeness check (each stage name in stage_out is rendered on the page) runs before the page is called done.
  - Scope never shrinks (D39) applies to views, not just to heads.

## 2026-11-23 Presentation: start from the reader, test the reader
Three presentation attempts (ladder, developments view, consume-mockups v1/v2) failed the same way: designed from pipeline fields, showed metadata (owners, counts, chips) instead of meaning, and were graded against the author's own checklist, which agents, Jev and Clef then confirmed. Adopted method: KITs (elicit needs) -> GDTA (goal -> decision -> L1/L2/L3 requirements) -> SA-oriented design + ICD 203 judgments (grounded, cited, entailment-checked synthesis) -> SAGAT-style reader test scored against data. See playbook/design/reader-first-briefing-method.md.

## 2026-12-14 Speed cards: time the step first
T329 (pick claim sentences to save parse time) failed both lines: the picker cost more than the full claim parse it replaced (ratio 0.81 against 2.0), and the full parse is only about 37 ms per story. Rule: before filing a speed-up card, time the step on 10 stories and write the figure in the card's why. If the step is already cheap, the card is not filed. Related: a bar on a whole-chain time cannot be moved by one step that is not the slow part (T329 line 1 was reworded before its run for this reason).
