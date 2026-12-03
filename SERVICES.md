# Workspace URLs

Every URL we use. Every localhost row checked from this machine with curl at 2026-12-03 (external rows not checked). `up`/200 = answered, `down` = not running (on-demand or stopped). Nothing here was started to check it.
Start and stop: `./service.sh up | reset | down`, `./service.sh start <name>`. Knowledge-pipeline page detail (what each shows, what builds it): `knowledge_pipeline/services.md`. Ports and rules: `CLAUDE.md`.

## Two workspaces, two ledgers (owner, 2026-12-03). Keep them apart.

| | MAIN: the World knowledge engine | RESEARCH: the knowledge pipeline |
|---|---|---|
| Purpose | Get the World knowledge engine online (a CPU reader in place of Clef), using what the research learns | Research only: refine how knowledge is read, consolidated and delivered (playbook 00, 00.1) |
| Ledger store | `ledger/ledger.jsonl` | `knowledge_pipeline/.ledger/ledger.jsonl` |
| Ledger tool | `node tools/ledger.mjs` (ids like T-0035, S-0003, C-0014) | `cd knowledge_pipeline/.ledger && node cp.mjs` (ids like T171, D57, L3066) |
| Viewer | none | http://localhost:18766 |
| Engine and pages | World engine http://localhost:8100/worldengine (service :8112); method `docs/research/2026-10-18 Fable method.md` | Everything below this section (Knowledge page, bench, gates, window runner) |
| Status | Last ledger write 2026-11-12 | Active; loop on HOLD (D57, L3037) |
| Link between them | Playbook 00 section 18.1: the World engine is one consumer of the unified knowledge system. The CPU reader's record (BitMob Expert 1 engine cards) is in the research ledger (Engine tab :18766/#engine). | Research results are the evidence the main ledger needs; no bridge notes written yet |

Rule: a research decision (T171 to T180 and any new D-line) goes in the research ledger only. A statement about the engine going online goes in the main ledger, citing the research ledger line as evidence. Never call the research ledger "main".

## Knowledge pipeline: pages in current use (2026-12-03, loop on HOLD, D57 L3037)

Start here: the Knowledge page (first row) and the ledger viewer Work tab (next section). Plan: `knowledge_pipeline/playbook/00.1-knowledge-enhancement-v1.md` (the 00.1 section drafts and audits live in `_remove/knowledge-viz-plan/`, not yet in 00.1). Record: `knowledge_pipeline/.ledger/ledger.jsonl` (L3029 to L3066: ladder built, developments grouping FAIL, reader measure V2-B FAIL; page stays PROVISIONAL). Full per-page detail: `knowledge_pipeline/services.md`.

| URL | What | File (last changed) | Status |
|---|---|---|---|
| http://localhost:8100/mockups/knowledge-raw/index.html | Knowledge pipeline page: Status, Knowledge, Concepts, Developments views. Pipeline-window source = runs-e2e-101; Fiona and Gulf stay in the picker (c1, mix; u1 and ce1 hidden, D56). With 5+ domains in a window the Developments tab shows the ladder (IPTC level 1 > Area > developments). Reads the bench through the console at `/sim-api/` | `demo/mockups/knowledge-raw/index.html` (2026-11-26 01:11, uncommitted) | 200 |
| http://localhost:8100/mockups/knowledge-raw/index.html?src=trace:/workspace/demo/mockups/structure-live/runs-e2e-101 | Same page on the historical pile (464 articles). Click Next until 7 steps are lit, step 5 Knowledge, tab Developments | same file | 200 |
| http://localhost:8100/mockups/knowledge-raw/index.html?src=trace:/workspace/demo/mockups/structure-live/runs-e2e-102 | Same page on the live pile (904 articles, last 10 h of the queue, built 11-26) | same file | 200 |
| http://localhost:8100/docs/notes/sim/index.html | **Pipeline simulation (the article-by-article test page).** Pick one of 230 predefined articles (200 golden set, 30 from the news queue), paste your own, or stream real news through it. Shows the funnel (what happens to every article), a scoreboard of each step against outside truth, and for one article: 1 what the models say, 2 BitMob tools, 3 what the tools found, 4 claims and evidence sentence by sentence, 5 BitMob models, 6 how the pipeline uses this, 7 what ran and how long; plus Stream mode and the Resource ledger panel. This is the same page as :18770 below, shown through the console (local only, reads the bench via `/sim-api/`; needs the bench running) | `knowledge_pipeline/simulation/index.html` (2026-11-20 12:19), route `demo/server.py:710` | 200 |
| http://localhost:18770/ | Simulation bench itself (direct port; owner's; PID 2912166, restarted 11-26 with the ladder code): one article or a stream through the chain; serves the `/api/raw/*` feeds (incl. `/api/raw/ladder`) the Knowledge page reads. Restart only when the owner says: `/workspace/models/embed-zs/.venv/bin/python /workspace/knowledge_pipeline/simulation/server.py` | `knowledge_pipeline/simulation/index.html` (2026-11-20 12:19), server `simulation/server.py` (changed 11-26) | 200 |
| http://localhost:8100/mockups/knowledge-raw/executive-brief.html | Morning Brief mock-up (consume design D1, L3003) | `demo/mockups/knowledge-raw/executive-brief.html` (2026-11-23 23:08) | 200 |
| http://localhost:8100/mockups/knowledge-raw/brief-mockup.html | Knowledge Ladder mock-up (older; the working ladder is the Developments tab above) | `demo/mockups/knowledge-raw/brief-mockup.html` (2026-11-23 09:21) | 200 |
| http://localhost:8100/mockups/structure-live/index.html | Structure pack, live (temporary, T158); also holds the staged area stores `area-c1`, `area-mix`, `area-u1` and the window folders `runs-e2e-101`, `runs-e2e-102` | `demo/mockups/structure-live/index.html` (2026-11-20 08:10) | 200 |
| http://localhost:8100/mockups/target-state/index.html | Target state per element | `demo/mockups/target-state/index.html` (2026-11-18 15:57) | 200 |
| http://localhost:18771/ | Temporary second bench started by `check-raw-complete.py`; stopped. Never the owner's :18770 | none | down (expected) |
| https://claude.ai/artifact/SnzE3t8XAREphM9z3VCeet | Reader-first briefing method (published page, L3004) | `knowledge_pipeline/playbook/design/reader-first-briefing-method.md` | not checked |
| http://localhost:8100/mockups/structure-live/first-run.html | Structure pack first run (11-18): real news articles through the IPTC plus WordNet lookup, first result page | `demo/mockups/structure-live/first-run.html` (2026-11-18 11:28) | 200 |
| http://localhost:8100/mockups/structure-live/mockup.html | "New wording" mock-up for the structure pack (11-18) | `demo/mockups/structure-live/mockup.html` (2026-11-18 13:16) | 200 |

## Knowledge pipeline: local pages, not served (open from disk; all under `/workspace/_remove/`)

Added 2026-12-03 after the owner pointed out missing pages. The ones that bring in articles and show the consolidation are the presentation-process pages: the same real articles shown three ways (text, headlines, design) for three sets: Fiona the hippo (c1), Gulf strikes + energy (mix) and a mixed stream (sports, politics, business). Which one is "the test" is for the owner to confirm.

| File | What | Last changed |
|---|---|---|
| `_remove/presentation-process/out/c1/{text,headlines,design}.html` | Fiona the hippo: articles consolidated, three presentations | 2026-11-23 23:50 |
| `_remove/presentation-process/out/mix/{text,headlines,design}.html` | Gulf strikes + energy: same three presentations | 2026-11-23 23:50 |
| `_remove/presentation-process/out/stream/{text,headlines,design}.html` | Mixed stream (sports, politics, business): same three presentations | 2026-11-23 23:50 |
| `_remove/presentation-process/owner-check.html` | Owner timed check (SAGAT-style freeze probe); the timed read was declined as a pass bar, D56 L3029 | 2026-11-23 23:43 |
| `_remove/consume-mockups/index.html` | Four ways to present the same six developments (d1 executive brief, d2 development cards, d3 situation board, d4 connection map) | 2026-11-23 21:49 |
| `_remove/knowledge-area-plan/knowledge-area-plan.html` | Knowledge area plan: Fiona and Gulf | 2026-11-25 17:46 |
| `_remove/knowledge-viz-plan/plan.html` | Knowledge Area Improvement Plan (current plan page) | 2026-11-25 21:56 |
| `_remove/remove_later/knowledge_flow_mockup.html`, `cascade_mockup.html` | Older flow and cascade mock-ups (10-31, 11-01) | 2026-11-01 |
| `knowledge_pipeline/projects/world-state/scorecard.html` | Scorecard (11-01), with `scorecard_template.html`, `flow_mockup_template*.html` | 2026-11-01 |


## Simulation family tree (2026-12-03: which one is the parent)

There is no single page that controls everything. The parent of every article-by-article page is one server; the window runner and the checks sit beside it and run the same code.

| Level | What | Where | How it starts |
|---|---|---|---|
| **Parent (runtime)** | Simulation bench server: loads the real pipeline (`analyze2`, `live_trace`, `raw_core`, `g4_align`...) and serves every `/api/*` feed | `knowledge_pipeline/simulation/server.py`, port :18770 | By hand (not in `service.yaml`): `/workspace/models/embed-zs/.venv/bin/python /workspace/knowledge_pipeline/simulation/server.py` |
| Child page 1 | **Pipeline simulation**: pick one of 230 articles, 7-part breakdown, Stream mode, funnel, scoreboard | `simulation/index.html`; console route http://localhost:8100/docs/notes/sim/index.html | Needs the parent |
| Child page 2 | **Knowledge pipeline page**: consolidation (Status, Knowledge, Concepts, Developments ladder), reads `/api/raw/*` through `/sim-api/` | `demo/mockups/knowledge-raw/index.html`; code `simulation/raw-units.py` | Needs the parent, or `?src=trace:<window folder>` for a saved window |
| Window runner (batch, no port) | ONE end-to-end window then exit: live trace, slow clock, consolidate, gate (`check-flow.py`), align. Writes `demo/mockups/structure-live/runs-e2e-<n>/` that the pages above and the Structure pack read | `knowledge_pipeline/kit/live/chain_windows.py` | By the loop or by hand; 60 min cap |
| Checks (gates) | `check-raw-complete.py`, `check-ladder.py`, `check-developments*.py`, `check-flow.py`, ... prove the pages and the chain | `knowledge_pipeline/simulation/check-*.py` | By hand or from the window runner |
| Above all of it | The improvement loop and the record: poller `kit/live/poll_live.py` (every 3 min), `kit/live/tick.py`, ledger `knowledge_pipeline/.ledger/` (`cp.mjs`), viewer :18766. This is the controller, not the simulation | `knowledge_pipeline/kit/live/` | `./service.sh start ledger-viewer`; poller running now |

Source of the "same code" claim: `projects/world-state/live_trace_v4.py` docstring ("the page and the chain run the same code").

## Ledger viewer (knowledge pipeline record, port 18766, `./service.sh start ledger-viewer`)

| URL | What | Status |
|---|---|---|
| http://localhost:18766/ | Home (Story, Live, Map, Work, Quality, Rules tabs) | 200 |
| http://localhost:18766/#work | Work tab: owner decisions (NEEDS YOU), tasks in progress and blocked. Where to answer T171 to T180 | 200 |
| http://localhost:18766/#engine | Engine tab: the engine card, the record | 200 |
| http://localhost:18766/#training | Training tab: every model's trust grid, curves, live jobs | 200 |
| http://localhost:18766/data | Raw ledger data (JSON; the page and health check read it) | 200 |

## Console (port 8100, `./service.sh up`): pages

| URL | What | Status |
|---|---|---|
| http://localhost:8100/ | Console home | 200 |
| http://localhost:8100/worldengine | World Engine | 200 |
| http://localhost:8100/worldengine-how | How the World Engine works | 200 |
| http://localhost:8100/flow | Flow | 200 |
| http://localhost:8100/flow-classic | Flow, classic | 200 |
| http://localhost:8100/flow-lab | Flow lab | 200 |
| http://localhost:8100/compare | Compare models | 200 |
| http://localhost:8100/scenarios | Scenarios | 200 |
| http://localhost:8100/models | Model registry | 200 |
| http://localhost:8100/report | Report | 200 |
| http://localhost:8100/latent | Latent | 200 |
| http://localhost:8100/handcheck | Hand check | 200 |
| http://localhost:8100/imagelab | Image lab | 200 |
| http://localhost:8100/personalab | Persona lab (moves to /worldengine) | 302 (redirect) |

## Console: knowledge-pipeline mock-ups (`/mockups/<name>/`)

| URL | What | Status |
|---|---|---|
| http://localhost:8100/mockups/gates/index.html | Reading gates: scoreboard, loop map, four numbers per head (the working view) | 200 |
| http://localhost:8100/mockups/solver/index.html | BitMob Solver: the chain step by step | 200 |
| http://localhost:8100/mockups/bitmobs/index.html | How an article is read: tools and models per head | 200 |
| http://localhost:8100/mockups/state/index.html | Pulse state | 200 |
| http://localhost:8100/mockups/learned/index.html | What we learned | 200 |
| http://localhost:8100/mockups/decider/index.html | Decider demo (Lean/Rust decider) | 200 |
| http://localhost:8100/mockups/trainer/index.html | Trainer live status | 200 |
| http://localhost:8100/mockups/training-curve/ | Training curve | 200 |
| http://localhost:8100/mockups/article-beats/ | One article, four beats | 200 |
| http://localhost:8100/mockups/article-levels/ | One article, four levels | 200 |
| http://localhost:8100/mockups/article-techniques/ | Techniques on one article | 200 |
| http://localhost:8100/mockups/article-relations/ | Sentences to relations | 200 |
| http://localhost:8100/mockups/clusters/ | Topic shape test (superseded) | 200 |
| http://localhost:8100/mockups/index.html | Older mock-up index | 200 |

## Services behind the console (ports; internal, not pages)

| URL | What | Status |
|---|---|---|
| http://localhost:8018/health | Local Clef Flash Q4 (approved; MM3 local reviewer, labelling) | 200 |
| http://localhost:8112/live?since=0 | World Engine service | 200 |
| http://localhost:8020/health | BitMob CPU classifier | 200 |
| http://localhost:8023/health | BitMob Domain / pulse reader (v6b-student); not the default, network exposure needs a yes | down |
| http://localhost:8021/health | BitMob reader for the World engine (on demand) | down |
| http://localhost:8140/health | News reader queue (on demand) | 200 |
| http://localhost:8200/api/status | Voice server (reached through the console at /voice/ws) | 200 |
| http://localhost:8091/health | Winnow-12B, GPU; legacy, needs a yes | down |
| http://localhost:8010/v1/models | kev-4b, GPU | down |
| http://localhost:8017/healthz | Clef Flash bf16, GPU, runs alone | down |
| http://localhost:8038/healthz | Clef Flash NVFP4, GPU | down |
| http://localhost:8019/health | Clef Flash Q2_K, GPU | down |

## External

| URL | What | Status |
|---|---|---|
| https://api.typesafe.ai | Hosted Jev API (code and questions only for reviews; costs money; needs a yes) | not checked |
| https://www.kaggle.com/code/coreygorman/kp-t67-ner-bakeoff | Kaggle kernel kp-t67-ner-bakeoff (queued) | not checked |
