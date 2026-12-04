# H6 placement and branch review (plan only, read-only)

Date of check: 2026-12-03. Branch: pipeline-integration. Method: git status/log/ls-files/check-ignore/log -1, grep and sed reads. No MM3 run was made. "(mine)" = my reading from names, docs and short greps; I did not open every file.

Shortcode: [H2] current session (letter from the system prompt, Haiku 5.5). Digit: ~/.claude/settings.json has no effortLevel key (grep returned nothing), so the digit is unverified. Treat as "(inherited, level unknown)".

## PART 1 - PLACEMENT TABLE

Side key: OP = operational (build-time), RT = run-time (per article), JOIN = serves both, CONS = World Engine consumer, LEG = exploration/legacy.
Stage key: OP stages Frame, Define, Teach, Train, Prove, Ship+watch, Learn. RT stages Read, Understand, Extract, Connect, Knowledge, World state, Decision.
"Keeps running unchanged?" = my reading.

| Path / URL | What it is | SIDE | Stage | Git | Last change | Keeps running unchanged? |
|---|---|---|---|---|---|---|
| /workspace/GO.md | Session handoff, rewritten by hand | JOIN | Learn | tracked | 2026-12-03 | yes (text, not a runner) |
| knowledge_pipeline/GO-history-2026-11-01.md, -11-12.md, -11-26.md | Older handoff snapshots | OP | Learn | not checked | 2026-11-01..11-26 (name) | yes, as archive |
| knowledge_pipeline/ACCEPTANCE.md | Acceptance criteria | OP | Define | tracked | 2026-10-29 | yes |
| knowledge_pipeline/EVIDENCE.md | Evidence rules | OP | Prove | tracked | 2026-10-29 | yes |
| knowledge_pipeline/LESSONS_LEARNED.md | Lessons (copy 1) | OP | Learn | tracked | 2026-11-25 | yes; duplicate of copy 2, pick one |
| knowledge_pipeline/.ledger/LESSONS_LEARNED.md | Lessons (copy 2) | OP | Learn | tracked | 2026-11-11 | superseded by copy 1 in date; merge |
| knowledge_pipeline/prd/ (2 files) | Product notes | OP | Define | tracked | 2026-10-29 | yes |
| knowledge_pipeline/workstreams/ (1 file) | Workstream notes | OP | Frame | tracked | 2026-10-29 | yes |
| knowledge_pipeline/xtest/ (57 files) | Cross-family test sets and results | OP | Prove (playbook 12) | tracked | 2026-11-07 | yes |
| knowledge_pipeline/templates/ (3 files) | Task card, model card, gate report | OP | Define / Ship | tracked | 2026-10-29 | yes |
| knowledge_pipeline/playbook/ (38 files) | Playbook chapters 00-16, README | OP | all (Define..Learn) | tracked | 2026-11-25 | yes |
| docs/research/2026-10-18 Fable method.md | The method doc (12 steps) | OP | Frame (method) | tracked | 2026-10-18 | yes; source as-is |
| knowledge_pipeline/.ledger/ledger.jsonl | Research ledger store | OP | Learn (record) | tracked | 2026-12-03 | yes; it is the write target |
| knowledge_pipeline/.ledger/cp.mjs | Research ledger CLI and viewer server (serve, :18766) | OP | Ship+watch | tracked | 2026-11-15 | yes |
| knowledge_pipeline/.ledger/engine.mjs | Engine card helper | OP | Learn | tracked | 2026-11-04 | yes |
| knowledge_pipeline/.ledger/viewer.html | Viewer page (Story, Live, Map, Work, Quality, Rules, Engine, Training) | OP | Ship+watch | tracked | 2026-11-15 | yes |
| knowledge_pipeline/.ledger/contract/ (18 files) | Ledger contract v1.0 | OP | Define (rules) | tracked | 2026-11-15 | yes |
| knowledge_pipeline/kit/live/ (poller, heartbeat, health, tick, chain_windows, monitor_pages, job, loop_beat, sweep) | Poller, heartbeats, health, window runner | OP | Ship+watch / Learn | tracked | 2026-11-21 | yes; chain_windows is a RT driver (see row below) |
| knowledge_pipeline/kit/teacher/, kit/student/, kit/eval/ | Teacher labels, student training, scoring | OP | Teach / Train / Prove | tracked | 2026-11-21 (kit/) | yes |
| knowledge_pipeline/agentic/ (16 files) | Agent briefs and experiments | LEG | exploration | tracked | 2026-11-04 | (mine) not in the integration; keep as reference |
| knowledge_pipeline/training/training.json | Training tab data, rebuilt by tick.py via build_training.py | OP | Ship+watch | tracked | 2026-12-03 | churn (rebuilt every 180 s) |
| knowledge_pipeline/runs-live/*.json (health, improvement-loop, poller, sweep; 5 files) | One heartbeat per job | OP | Ship+watch | tracked | 2026-12-03 | churn; written by heartbeat.py |
| knowledge_pipeline/runs-history.jsonl | Finished-run history (appended) | OP | Ship+watch | tracked | 2026-12-03 | append-only; keep tracked or move |
| knowledge_pipeline/runs/ (213 files) | Older run outputs | OP | Prove | tracked | 2026-11-21 | yes, as record |
| knowledge_pipeline/runs/g4/ | G4 run output (33 MB) | OP | Prove | IGNORED (.gitignore:90) | 2026-12-03 | never commit |
| demo/mockups/trainer/live.json | Trainer live page data, read by tools/hw.py:108 | OP | Ship+watch | tracked | 2026-12-03 | churn; writer not found by grep (mine) |
| demo/mockups/trainer/index.html, status.json, ledger.json | Trainer page and its data | OP | Ship+watch | tracked | (not checked) | yes |
| demo/mockups/gates/ (2 files) | Reading gates page (working view) | OP | Prove / Learn | tracked | 2026-11-15 | yes; built by gates_heads.py |
| knowledge_pipeline/projects/world-state/build_training.py, gates_heads.py, scoreboard.py, pulse_assemble.py | Builders for training, gates, scoreboard | OP | Ship+watch / Prove | tracked | 2026-11-11..11-15 | yes |
| knowledge_pipeline/projects/world-state/phases.json | Phase definitions read by the viewer (cp.mjs liveData) | JOIN | Learn | tracked | 2026-11-04 | yes |
| knowledge_pipeline/projects/world-state/analyze2.py | Per-article analysis (the run-time core) | RT | Read..Connect | tracked | 2026-11-21 | yes |
| projects/world-state/live_trace.py, live_trace_v4.py | Live chain per article ("page and chain run the same code") | RT | Read..Connect | tracked | 2026-11-21 | yes |
| projects/world-state/slow_clock.py | Slow pass per traced article | RT | Understand | tracked | 2026-11-21 | yes |
| projects/world-state/slow_consolidate.py | Consolidation across a window | RT | Knowledge | tracked | 2026-11-25 | yes |
| projects/world-state/journal.py | Per-article journal | RT | Connect | tracked | 2026-11-21 | yes |
| projects/world-state/g4_align.py | Alignment to outside truth (G4) | JOIN | Knowledge / Prove | tracked | 2026-11-25 | yes (mine: it is measured against outside data) |
| projects/world-state/claims_v1.py | Claims extraction | RT | Extract | tracked | 2026-11-25 | yes |
| projects/world-state/fewnerd_typing.py | Entity typing (Few-NERD) | RT | Extract | tracked | 2026-11-21 | yes |
| projects/world-state/facts_lib.py | Shared fact helpers | RT | Extract | tracked | 2026-11-16 | yes |
| projects/world-state/lexicons.json | Lexicons used by the chain | RT | Read | tracked | 2026-11-25 | yes |
| projects/world-state/ladder_v0.py | Ladder (IPTC level 1 > Area > developments) | RT | Knowledge | tracked | 2026-12-03 | yes; changed today |
| projects/world-state/developments_v0.py | Developments grouping | RT | Knowledge | tracked | 2026-12-03 | yes; changed today |
| projects/world-state/concepts_v0.py | Concepts layer | RT | Knowledge | tracked | 2026-11-25 | yes |
| projects/world-state/ledger_split.py | Splits the chain record | JOIN | Learn | tracked | 2026-11-21 | (mine) check before reuse |
| projects/world-state/resource_truth.py | Resource count (26 resources) | RT | World state | tracked | 2026-11-21 | yes |
| projects/world-state/decider.py | Decider (Lean/Rust side) | RT | Decision | tracked | 2026-11-07 | yes |
| projects/world-state/educate.py | Teaching the reader (education page) | OP | Teach | tracked | 2026-11-21 | (mine) keep; role judged from name |
| projects/world-state/runs/ (ignored; health_history.jsonl, sweep_history.jsonl, label_store) | Run history and label store | OP | Teach / Learn | IGNORED (knowledge_pipeline/projects/.gitignore:3 "runs/") | 2026-11-11 | yes, never commit |
| simulation/server.py (bench, :18770) | Parent of the simulation pages; /api/raw/* feeds | RT (viewer) | World state view | tracked | 2026-12-03 | yes; restart only with owner yes |
| simulation/raw-units.py | Feeds for the Knowledge page | RT (view) | Knowledge | tracked | (in simulation/ 223 files) | yes |
| simulation/check-*.py (gates) | Gates: check-flow, check-raw-complete, check-ladder, check-developments, check-alignment | OP | Prove | tracked | (in simulation/) | yes |
| simulation/index.html (console /docs/notes/sim) | Pipeline simulation page | RT (view) | all 7 steps | tracked | 2026-11-20 | yes |
| demo/mockups/knowledge-raw/index.html (+ executive-brief, brief-mockup, status.json) | Knowledge pipeline page | RT (view) | Knowledge | tracked, git status clean | 2026-12-03 | yes; no bench restart for page edits |
| demo/mockups/structure-live/ (14 tracked files, ~118 KB; trace-fwd*, trace-v* folders) | Structure pack and old trace folders | LEG (tracked trace folders) + RT output | World state | tracked (trace-*), IGNORED runs-*/ (.gitignore:86) | 2026-11-21 | runs-* keep ignored; tracked trace-* are candidates to move |
| demo/mockups/structure-live/runs-e2e-101, runs-e2e-102 | Window outputs (historical 464 and live 904 articles) | RT output | World state | IGNORED (verified: git check-ignore -v gives .gitignore:86) | not checked | never commit |
| _remove/ (28 MB) | Plan and presentation pages (knowledge-viz-plan, presentation-process, consume-mockups, knowledge-area-plan) | LEG | exploration | IGNORED (.gitignore:57) | 2026-11-21 | not in git: risk, the plan pages SERVICES.md points to are not versioned |
| probes/world-engine/ (91 files) | World Engine service (world_service2.py, :8112), rules_v2 | CONS | consumer | tracked | 2026-10-22 | yes, unchanged |
| probes/persona/rules_v2/ (30 files) | Rules set that WE_RULES=rules_v2 selects (service.yaml world entry) | CONS | consumer | tracked | 2026-10-06 | yes, unchanged |
| probes/cpu_engine.py (:8020) and pulse_reader.py (:8023) | CPU classifier, Domain reader | JOIN (BitMob) | Train / Ship | tracked | (not checked) | yes |
| ledger/ledger.jsonl (main ledger) | World Engine record | CONS | record | tracked | 2026-11-15 | yes |
| tools/ledger.mjs | Main ledger tool | CONS | record | tracked | 2026-10-18 | yes |
| tools/mm3local | MM3 reviewer on local Clef | JOIN | Prove (verdicts) | tracked | 2026-10-19 | yes |
| tools/mm3hosted | MM3 reviewer on hosted Jev (costs money) | JOIN | Prove (verdicts) | tracked | 2026-10-19 | yes; needs owner yes per call |
| tools/check_models.py | Model-id hygiene check | OP | Ship | tracked | 2026-10-17 | yes |
| demo/models.json, demo/backends.py | Model registry by name | JOIN | Define / Ship | tracked | 2026-11-11 | yes |
| demo/server.py (console :8100) | Serves every page; /sim-api/ proxy (line 675-684) | JOIN | viewer | tracked | 2026-12-03 | yes |
| newsreader/ (queue :8140, bitmob/ 241 files) | News queue and BitMob reader code | JOIN | Read (queue) / Train | tracked (bitmob/ 241) | (not checked) | yes; note label store path below |
| data/ (160 MB) | Weights, labels, queue.sqlite, npz | not in git | never | IGNORED (.gitignore:15), 0 tracked | 2026-11-18 | never commit |
| models/ (185 MB) | Local model weights and envs | not in git | never | IGNORED (.gitignore:42) | 2026-11-03 | never commit |
| checkpoints/ , transfer/ , logs/ | Checkpoints, tar copies, service logs | not in git | never | IGNORED (checkpoints/ .gitignore:62-66 region; transfer/ .gitignore:58; logs/ .gitignore:16) | (not checked) | never commit |
| .env, secrets/ | API keys (TYPESAFE, ANTHROPIC, OUTSIDE_API_KEYS) | not in git | never | .env IGNORED (.gitignore:2), secrets/ IGNORED (.gitignore:7), .env untracked (verified) | 2026-10-16 | never commit |

Notes on the table:
- Run-time module list: all 21 names in the owner brief exist and are tracked (verified). None was opened line by line; the RT/OP labels come from names and docs (mine).
- simulation/, knowledge_pipeline/kit/live/chain_windows.py: a window runner that drives the RT chain. Its side is JOIN.

## PART 2 - BRANCH AND COMMIT MAP (pipeline-integration)

Commands run:
- git status --short: 6 modified files, nothing untracked-not-ignored (git ls-files -o --exclude-standard returned 0 files).
- git log --oneline -8: 34c087f, 920e746, a95e0ef, 3d472f6, c85478c, 08630dd, df2a4c3, 4cf505d.
- git diff --stat HEAD: 6 files, 6 insertions, 6 deletions (each is a one-line JSON timestamp change).

Modified files and what writes them:
- knowledge_pipeline/runs-live/{health,improvement-loop,poller,sweep}.json: heartbeats written by kit/live/heartbeat.py (poller every 180 s via poll_live.py, PID 49810 running). Tracked. CHURN.
- knowledge_pipeline/training/training.json: rebuilt by build_training.py via kit/live/tick.py:2 ("rebuilds training/training.json"). Served by cp.mjs at /training (cp.mjs:283-287). Tracked. CHURN.
- demo/mockups/trainer/live.json: read by tools/hw.py:108. No writer found by grep over knowledge_pipeline/kit/live, projects/world-state, tools and demo (mine). Tracked. CHURN.

Proposal (not done): commit never these six files as part of this work. Options, for the plan to choose: (a) git update-index --skip-worktree on the six paths (local only, fragile), or (b) move the churn files under an ignored path (e.g. add knowledge_pipeline/runs-live/ and the two JSON files to .gitignore and untrack them with git rm --cached, owner decision), or (c) leave tracked and commit only on owner ask. The repo is PUBLIC (mvp-scale/workspace), so every commit publishes these timestamps.

Must never be committed (verified):
- /data/ : IGNORED (.gitignore:15), 0 tracked files.
- Secrets: .env and .env.* IGNORED (.gitignore:2-3); *.pem, *.key IGNORED (.gitignore:5-6); secrets/ IGNORED (.gitignore:7). .env is untracked. Note: .env holds TYPESAFE_API_KEY, ANTHROPIC_API_KEY, OUTSIDE_API_KEYS (names only, values not read).
- demo/mockups/structure-live/runs-e2e-101 and runs-e2e-102: IGNORED. git check-ignore -v gives .gitignore:86 "/demo/mockups/structure-live/runs-*/".
- knowledge_pipeline/runs/g4/: IGNORED (.gitignore:90), 33 MB, not tracked.
- Files over 50 MB: none tracked (du check over git ls-files returned nothing). None untracked-not-ignored (git ls-files -o --exclude-standard is empty). Large ignored items: models/ 185 MB, data/ 160 MB, projects/world-state/runs 11 MB, structure-live runs-* ignored.
- Other large ignored items in the find output: transfer/workspace-2026-10-19.tar, checkpoints/checkpoint-500/*.safetensors, models/* safetensors, data/*.npz, *.jsonl under data/. All ignored by the rules named.

Ledger and contract tracking:
- knowledge_pipeline/.ledger/ledger.jsonl: TRACKED, last commit 2026-12-03.
- knowledge_pipeline/.ledger/contract/: TRACKED (18 files), last commit 2026-11-15 (c664896).
- /workspace/ledger/ledger.jsonl (main): TRACKED, last change 2026-11-15.
- Warning: knowledge_pipeline/projects/.gitignore:3 ignores "*.jsonl" and "runs/" for the whole projects/ tree. A NEW .jsonl under projects/ would be silently ignored. Existing tracked files are unaffected. The new ledger project folder should not sit under projects/ for this reason (mine).

## PART 3 - PAGE / VIEWER CUT-OVER FACTS

Viewer start and data paths:
- service.yaml ledger-viewer entry: port 18766, cwd knowledge_pipeline/.ledger, cmd node cp.mjs serve --port 18766, health /data. Started with ./service.sh start ledger-viewer.
- cp.mjs:249-253 liveData: heartbeats read from <project>/../runs-live (so the project folder is knowledge_pipeline/.ledger, and the runs-live sits at its parent).
- cp.mjs:256-261 histRead: history read from <project>/../runs-history.jsonl.
- cp.mjs:283-287 (training route): <project>/../training/training.json, else 404 "run build_training.py".
- cp.mjs:265-266 phases (viewer reads phases.json via liveData): <project>/../projects/world-state/phases.json.
- The project folder is the cwd: knowledge_pipeline/.ledger/ledger.jsonl. A NEW ledger project folder must sit at the same depth under knowledge_pipeline/ (sibling of runs-live/, runs-history.jsonl, training/, projects/world-state/), or the Live, Training and Engine data will go blank. Changing the cwd in service.yaml is the other option.

Console to bench route:
- demo/server.py:11-12: /docs/notes/sim and /sim-api/* go to self._sim.
- demo/server.py:675-684: _sim forwards to http://127.0.0.1:18770/api/<rest> per request. If the bench is down it returns 502 with the start command.
- demo/server.py:13-17: /mockups/* serves files from demo/mockups/ from disk on each request.
- Consequence (mine): edits to demo/mockups/knowledge-raw/index.html, gates pages and structure-live pages need NO restart of the console or the bench (static read per request). Edits to simulation/server.py or raw-units.py DO need a bench restart, and that needs an owner yes (SERVICES.md:30).
- The page's ?src=trace:<dir> mode: the page reads a window folder (SERVICES.md:27-28). I did not open the page JS, so I cannot confirm whether that mode goes through /sim-api/ or reads the folder directly (not checked).

Processes running now (PIDs only, nothing touched). From ps -eo pid,etimes,args:
- 49810 python3 -I poll_live.py --every 180 (poller; elapsed 1876751 s)
- 540433 node cp.mjs serve --port 18766 (ledger viewer; in service.yaml)
- 2565557 /workspace/kev/.venv/bin/python world_service2.py (World engine :8112; in service.yaml)
- 2565645 /workspace/voice/.venv/bin/python server.py (voice :8200)
- 2566166 /workspace/models/embed-zs/.venv/bin/python /workspace/probes/cpu_engine.py (CPU classifier :8020)
- 2581271 python3 /workspace/demo/server.py (console :8100)
- 2912166 /workspace/models/embed-zs/.venv/bin/python simulation/server.py (bench :18770; not in service.yaml, started by hand; matches SERVICES.md:30)
- Not running at the moment (per ps grep): pulse_reader.py, engine_reader.py, chain_windows, live_trace, slow_clock, health.py.
- Clef :8018 was not checked with ps (the grep did not include llama). services.md claims it answers 200; not verified here.

## Other facts and gaps
- SERVICES.md:30 says knowledge-raw/index.html is "uncommitted". git status (start of session) and git status --short demo/mockups/knowledge-raw both show it clean. The row is out of date (mine).
- SERVICES.md:30 bench PID 2912166 matches ps.
- Not checked: GO-history files tracked status; the knowledge-raw page JS for ?src=trace; the contents of simulation/ and kit/ beyond names; phases.json content; whether /workspace/ledger is in service.yaml (not listed there).
- MM3: not used.
