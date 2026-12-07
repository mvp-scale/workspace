# GO: current handoff (rewritten 2026-12-07 night by [S?]; owner words in the ledger up to L3575)

FIRST: read `http://localhost:18766/data` (or run `cd knowledge_pipeline/.ledger && node cp.mjs check`), then answer the owner's open decisions below; start no agent wave and no live run until the owner says yes.
This file is the only handoff; do not read `knowledge_pipeline/GO-history-*.md` or older memory notes about the World Engine or Clef. Read any cited line with `sed -n 'NNNNp' knowledge_pipeline/.ledger/ledger.jsonl | cut -c1-700` (L#### = ledger line) and any commit with `git show <sha>`. Live counts come from the page, not from here.

## Goal (CLAUDE.md "Goal" and "No legacy frame")
Bring the seven-stage knowledge pipeline (Read, Understand, Extract, Connect, Knowledge, World state, Decision; claims and evidence; local CPU, real time, non-agentic) in as the decision system through contract v2.0. Convert only: no new areas. BitMob consolidation is round two.

## Where we are
- Contract v2.0 is released and cut over (owner yes L3459, note L3475). Back-out: git tag `pre-contract-v2-2026-12-06`, branch `contract-v2-release` (the work tree is on it), ledger backup `data/backups/ledger-20261207T002652Z`, runbook 6A in `knowledge_pipeline/integration-2026-12-03/plan/cut-over-runbook.md`. Code is committed locally on the owner's word (2026-12-07); nothing is pushed.
- Built and scored (blind Haiku verdicts all FAIL as worded, reasons in the ledger; the cut-over stands): g6 replay patch, flags config T197, sighting store T195, known-before T196, cut-over T201 and T202, live walk-through T158 (window runs-e2e-104, scored L3563; latency missed, v4 is about 2.6 times slower than v3).
- Stage tasks filed under the Story tab (T203 to T215, reviewed by Opus, Haiku and MM3: a correct start, short-sighted, L3554). Draft v2.1 contract proposals L3562, NOT applied. First gate readings L3566 to L3570 (Q39 and Q40 fail, Q30 and Q36 thin passes); 19 gates have no measuring script.
- Pipeline tab mock-up and `opkp.py` (report, dry run, `run --go` NOT yet run) are committed in `knowledge_pipeline/integration-2026-12-05/pipeline-mock/` (README there); the sidebar name is Pipeline (owner L3575), building it into the viewer needs the owner yes.
- Services: poller `kit/live/poll_live.py` running, queue switch `kit/live/backlog.enabled` in place, bench :18770 untouched. No live window and no agent is running.
- COST: about 2M helper tokens were used on 2026-12-07 against the 600k daily budget (estimate). No new wave without the owner confirming scope and cost.

## Waiting on the owner (the page shows these as one NEEDS YOU task, T216)
1. T158 step 3: the owner's reaction to the window page http://localhost:8100/mockups/structure-live/index.html?base=trace-e2e104/ (recorded as notes, not labels).
2. Build the Pipeline tab into the viewer (viewer.html and a data route in cp.mjs, ledger kit files; one Sonnet builder; git checkout undoes it).
3. One `opkp.py run --minutes 45 --go` live window, and whether to schedule it (a standing job is owner-only).
4. Unpark T153 to T155 as the next phase (T152, T176, T179, T181 stay parked under D70 and D72).
5. Confirm or hold the next wave: building the stage gate scripts, about six Sonnet builders, roughly 600k tokens.
6. Batched, not blocking: contract amendments A1 to A13 (L3513) and the v2.1 proposals (L3562) go into v1.1 or v2.0; should a PROVISIONAL gate miss block a task.

## How to continue (owner words 2026-12-07: check in the code, clear and go, keep moving cleanly with MM3 and Haiku to guide)
- Each step: prediction and pass line in the ledger first; Sonnet builders on code only (never `/workspace/data`); a blind Haiku verdict from a different agent; MM3 `class` on the code; readings with `node cp.mjs measure`; misses recorded as misses.
- MM3: record in the ledger which one ran (the MCP tool is hosted Jev; `tools/mm3local` is local Clef); pass the `project` argument as a folder with its own .mm3 (projects/world-state, or /workspace/_remove/pipeline-one-page); `where` as a block list; each question one line, 160 characters at most; use `class`, not `loop`; the severity scale leans `high` at 0.3 to 0.45 without naming a defect, so judge by the concern questions and `drill` to find what it reacts to.
- Ledger: titles 60 characters, acceptance lines 200, steps 60; test new tasks on a copy (`--project <copy>`); `drop <id> "text" --who`; a verdict only from a completed task; `done` needs every step closed and a full commit sha. Owner asks live as blocked tasks whose text starts NEEDS YOU; only the main session writes the ledger.
- Runs: register a heartbeat (`kit/live/heartbeat.py` `beat`, then `finish` right after the process ends) before any run over 5 minutes; a window needs a `trace-<name>` symlink to show on the page.

## Loop rules
- Loop wake prompt: `/loop keep the knowledge pipeline loop going: follow /workspace/GO.md and its queue`. It lives only while the session is open, reads the page, reports from it, and starts nothing costly or owner-only; with only owner steps left it wakes hourly.
- COST RULE FIRST: while the day's helper tokens are over budget, launch no wave; state the estimate and wait for the owner's yes. Owner-only actions in CLAUDE.md need the yes too.
- Report from the page counts, never from memory; if the page and your words disagree, fix the ledger first. Plan faults are reported as BREAKING CHANGE. Article text never goes to a hosted model.
- Label every model action `[S2]` style; builders Sonnet, checks blind Haiku plus MM3; Opus or Fable only when the owner names it.
- Commit locally only when the owner has asked; keep article text, trace folders and `s04-proxy` rows out of commits; never push.

## Queue
`knowledge_pipeline/integration-2026-12-05/next_item.py --all` reads `queue.yaml`, the older 12-05 queue, so it reports nothing startable; the ledger lists T203 to T215 as ready and the ledger wins. Health: `python3 knowledge_pipeline/kit/live/health.py`.

## Do not pull in
World Engine and Clef work (`probes/world-engine`, `ledger/`, the 12-step Fable method, queue items S*, B*, ZMS, WHO, RCP, `fable-team/`), `next_steps.json`, playbook 16 and round cards, older GO files, and the older tasks and page lines that `session_start.py` prints.
