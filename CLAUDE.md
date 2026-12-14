# CLAUDE.md

Index for Claude Code in `/workspace`. Older product notes: `docs/reference/2026-10-18 CLAUDE.md archive (full product notes).md`.

## Goal
Bring the seven-stage knowledge pipeline in as the new decision system: **Read, Understand, Extract, Connect, Knowledge, World state, Decision**, with claims and evidence. The product is a world-news engine that works efficiently, shows clearly what it did, and is quick to change where a stage falls short. **Focus: knowledge pipeline contract v2.0** (`knowledge_pipeline/.ledger/contract/v2.0`, shown in the ledger viewer at :18766): every card moves a stage toward the goals in it; releasing the contract is owner-only.
- Local, CPU, real time, non-agentic: a fixed chain of tools and small CPU models; no model server needed to read an item; data does not leave the machine.
- Defined in `knowledge_pipeline/playbook/00-knowledge-pipeline-v1.md` and `00.1-knowledge-enhancement-v1.md` (do not edit 00.1); tools in `15-bitmob-stack.md`. Map and build order: `knowledge_pipeline/integration-2026-12-05/foundation/foundation-map.md`.

## No legacy frame
- This is a new system that never used Clef. Judge each stage on its own outputs against its own goals and outside truth.
- The World Engine (`probes/world-engine/`, its Clef questions and tolerance, the 12-step Fable method, `ledger/ledger.jsonl`), plus `voice/`, belong to one older consumer. They are reference only: never the goal, the bar, the priority or the next step, unless the owner asks for that work. Old goal and rules: `docs/reference/claude-md-world-engine-frame-2026-12-05.md`.
- Build the foundation before asking the owner about future state. Any pipeline view or plan starts from the full stage list; nothing is narrowed silently.

## How work is done
- Handoff: `GO.md` only. Queue: `knowledge_pipeline/integration-2026-12-05/queue.yaml` (`next_item.py --all`). Improvement loop: the gap register `knowledge_pipeline/integration-2026-12-05/plan-pack-2026-12-12/GAPS.md`; GO.md "Next" names the card to work. File cards with the `card-intake` skill.
- Record: the research ledger, `cd knowledge_pipeline/.ledger && node cp.mjs` (`.ledger/AGENTS.md` has the note rules). Record owner words verbatim before acting on them.
- Before each run: a prediction in the ledger and a pass line that can fail. After: score it. Never move a bar after results. No unattended job over 1 hour.
- Evidence: no claim without a ledger line, a file with its command, or an MM3 run id. Agreement with another model is not accuracy.
- Weak quality is not a blocker: wire every stage end to end with provisional output.
- MM3: use it freely for verdicts on our own write-ups, plans and code. The `mm3` MCP tool goes to hosted Jev; `tools/mm3local` goes to local Clef. Article text never goes to a hosted service. Record which one ran; record splits.
- Live code: the loop may apply a live-code fix itself only when the 230-story frozen replay is identical outside the gap and the gap's score beats its pre-written bar; each fix gets a local commit and a ledger line, and is never pushed (owner, ledger L4570).
- Owner only: spending beyond MM3 checks, other hosted calls, local GPU, deleting data, commit/push/publish, contract release, any other live pipeline or engine change, editing 00.1, restarting the bench :18770. No human raters.

## Where things are
- `knowledge_pipeline/`: `playbook/`, `projects/world-state/` (stage code), `kit/live/` (runners), `simulation/` (checks, bench), `.ledger/`. Run windows: `demo/mockups/structure-live/runs-e2e-<n>`.
- `newsreader/`: news queue; keeps article text 7 days (`NR_KEEP_DAYS`). `data/`: weights, labels, results, private runs; git-ignored, never commit article text. `demo/`: console and pages; model registry `demo/models.json` + `demo/backends.py`.
- `kev/`, `jeff/`, `jevbench/` are separate git repos: read their `AGENTS.md` / `IMPLEMENTATION.md` before changing them.

## Services
- `./service.sh up | reset | down`; `./service.sh start <name>` for on-demand services. Config `service.yaml`; details `START.md`.
- Ports in use: console 8100, news queue 8140, CPU classifier 8020, ledger viewer 18766, simulation bench 18770.
- Pipeline Python: `/workspace/models/embed-zs/.venv/bin/python`. CPU only: `CUDA_VISIBLE_DEVICES=`.

## Rules
- Do not start GPU models or legacy models (Winnow) without the user's yes.
- Models come from the registry by name. No model ids or addresses in code or pages (`python3 tools/check_models.py`).
- Pages: `Jev.el` and `textContent`, never `innerHTML` with data. Shared styles `demo/static/app.css`, helpers `demo/static/app.js`.
- Hosted models cost money: no hosted calls in tests or checks without asking.
- Probe runs go to `data/probe-runs-v2/`, never `data/bench/`.
- Kill processes by verified PID.
- Commit only when the user asks.

## After a compaction
- CLAUDE.md is re-read from disk; the chat summary is not the record. First moves: read `GO.md`, run `python3 knowledge_pipeline/kit/live/health.py`, read the last research-ledger lines. Trust those over the summary.
- Write decisions, corrections, predictions and run ids to the ledger when they happen. A good `/compact` focus line: "keep the seven-stage goal, ledger task ids and state, unscored predictions, the running job, open owner decisions, standing rules".
