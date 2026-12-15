# CLAUDE.md

Index for Claude Code in `/workspace`. Full product notes: `docs/reference/2026-10-18 CLAUDE.md archive (full product notes).md`.

## Goal
Bring the mature seven-stage knowledge pipeline in as the new decision system: **Read, Understand, Extract, Connect, Knowledge, World state, Decision**, with claims and evidence.
- Local, CPU, real time, non-agentic: a fixed chain of tools and small CPU models; no model server needed to read an item; data does not leave the machine.
- Defined in `knowledge_pipeline/playbook/00-knowledge-pipeline-v1.md` and `00.1-knowledge-enhancement-v1.md` (do not edit 00.1); tool/model stack in `15-bitmob-stack.md`.
- Current map and build order: `knowledge_pipeline/integration-2026-12-05/foundation/foundation-map.md`.

## No legacy frame
- This is a new system that never used Clef. Judge each stage on its own outputs against its own goals and outside truth.
- The World Engine (`probes/world-engine/`), its 328 Clef questions, its tolerance, the 12-step Fable method and `ledger/ledger.jsonl` belong to one older consumer. They are labelled reference only: never the goal, the bar, the priority or the next step, unless the owner asks for that work.
- Build the foundation before asking the owner about future state. Any pipeline view or plan starts from the full stage list; nothing is narrowed silently.
- Old goal and rules, for reference only: `docs/reference/claude-md-world-engine-frame-2026-12-05.md`.

## How work is done
- Handoff: `GO.md` only. Work queue: `knowledge_pipeline/integration-2026-12-05/queue.yaml` (`next_item.py --all`).
- Record: the research ledger, `cd knowledge_pipeline/.ledger && node cp.mjs` (`.ledger/AGENTS.md` note rules). Record owner words verbatim before acting on them.
- Before each run: a prediction in the ledger and a pass line that can fail. After: score it. Never move a bar after results. No unattended job over 1 hour.
- Evidence: no claim without a ledger line, a file with its command, or an MM3 run id. Agreement with another model is not accuracy.
- Weak quality is not a blocker: wire every stage end to end with provisional output.
- MM3: use it freely for verdicts on our own write-ups, plans and code (D73). The `mm3` MCP tool goes to hosted Jev; `tools/mm3local` goes to local Clef. Article text never goes to a hosted service. Record which one ran; splits are recorded.
- Owner only: spending beyond MM3 checks, other hosted calls, local GPU, deleting data, commit/push/publish, contract release, live pipeline code or live engine changes, editing 00.1, restarting the bench :18770. No human raters.

## Layout
| Path | Contents |
|---|---|
| `knowledge_pipeline/` | The pipeline: `playbook/`, `projects/world-state/` (stage code), `kit/live/` (runners), `simulation/` (pre-flight checks, bench), `.ledger/` |
| `demo/mockups/structure-live/` | Run windows (`runs-e2e-<n>`) |
| `newsreader/` | News queue service (:8140). Keeps article text 7 days (`NR_KEEP_DAYS`) |
| `data/` | Weights, labels, results, private run folders (git-ignored; never commit article text) |
| `demo/` | Console (:8100) and its pages; model registry `demo/models.json` + `demo/backends.py` |
| `kev/`, `jeff/`, `jevbench/` | Separate git repos. Read `kev/AGENTS.md`, `jevbench/IMPLEMENTATION.md` before changing them |
| `voice/` | Voice server (:8200) |
| `probes/`, `ledger/` | Older consumer (World Engine) and its record: reference only |

## Services
- `./service.sh up | reset | down`; `./service.sh start <name>` for on-demand services. Config `service.yaml`. Details `START.md`, `docs/service-architecture.md`.
- Ports: console 8100, news queue 8140, CPU classifier 8020, voice 8200, Clef 8018, World engine 8112, ledger viewer 18766 (fixed; `./service.sh start ledger-viewer`).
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
- CLAUDE.md is re-read from disk after every compaction; the chat summary is not the record.
- First moves: read `GO.md`, run `python3 knowledge_pipeline/kit/live/health.py`, read the last research-ledger lines. Trust those over the summary.
- Write decisions, corrections, predictions and run ids to the ledger when they happen.
- A good `/compact` focus line: "keep the seven-stage goal, ledger task ids and state, unscored predictions, the running job, open owner decisions, standing rules".
