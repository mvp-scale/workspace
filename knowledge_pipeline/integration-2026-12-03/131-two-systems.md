# 131 consensus: "two systems" in the knowledge pipeline (2026-12-03, read-only)

Session `[S3]` (Sonnet, effort digit from configured default, not confirmed live). I ran the three perspectives and both challenge rounds myself, as one agent, with no subagents and no model calls beyond this session. So this is one reader's three lenses, not three independent votes. Where I cite, I cite a file or a ledger id (L####, in knowledge_pipeline/.ledger/ledger.jsonl). "My reading" marks judgment.

Terms. Ledger = the append-only record of tasks, notes, decisions. Contract = the ledger's own rulebook (journey, capabilities, rules) in .ledger/contract/v1.0. 00 = playbook/00-knowledge-pipeline-v1.md, the design of record. 00.1 = playbook/00.1-knowledge-enhancement-v1.md, the Knowledge-area enhancement (rounds A..S). Bench = the simulation server (:18770) that feeds the Knowledge page.

## 0. What I found (facts)

There are not two systems. There are five tracks, and the word "pipeline" and the word "contract" each mean several things. That is why it feels like two.

| # | Track | What it is | Store | Contract / rulebook | Entry page | Status |
|---|---|---|---|---|---|---|
| A | Fable-method CPU reader (the workspace goal in /workspace/CLAUDE.md) | Replace Clef with a CPU reader inside the World engine; 12 steps | /workspace/ledger/ledger.jsonl (1416 lines, tools/ledger.mjs) | docs/research/2026-10-18 Fable method.md | `ledger board` (CLI); engine page /worldengine :8112 | Idle. Last write 2026-11-12; step 3 (human reference set) open, and no-human-raters is now a standing rule (memory) |
| B | Knowledge pipeline (main, my reading): model factory + Macro Pulse "five answers" loop | kit/, agentic/, playbook 01-16, BitMob heads, improvement loop (T42, T136, T181), health.py | knowledge_pipeline/.ledger/ledger.jsonl (3066 lines, cp.mjs) | .ledger/contract/v1.0 (released 2026-10-30, intact) + amendments A1-A6 | Ledger viewer :18766 (Engine, Work tabs); Reading gates :8100/mockups/gates | Loop file says "6 measures moved, 2 flat" (runs-live/improvement-loop.json); Engine tab and 5 pages STALE (session_start.py) |
| C | Playbook 00 (the system design) | Extract / Learn / Educate, G0-G6, layers sec 8, Pulse tuple sec 10, addendum sec 18 (2026-11-07) | one file, unchanged since 11-07 | 00 sec 5 "semantic data contract", sec 10 output contract | none (document) | Design of record; hard code dependency: check-raw-complete.py:126 reads its section 2 |
| D | 00.1 Knowledge enhancement | Developments, stable ids, lexicons-as-data, second source, ladder page; rounds A,D,E,V,B,C,F,G,S | same ledger, but ALL under one task T158 (332 events) | 00.1 file itself (standing rules 1-5) | :8100/mockups/knowledge-raw (bench :18770, simulation/) | Phase 1 PASS; B FAIL (3 tries); ladder built then partly superseded (L3036); V2-B FAIL (L3066); HOLD D57 |
| E | Exploration material | _remove/knowledge-viz-plan (drafts v1/v2, audits, experts, digest), GO.md body (11-26), GO-history files, mock-up pages | files, untracked or git-ignored | none | plan.html | Reference only |

The ledger's own task tags show the split. Contract v1.0 is the model-factory lifecycle (stages frame/define/teach/train/prove/ship/learn; domains D01-D08). 82 of 166 tasks carry a stage; the newest tagged work stops before the T148+ knowledge tasks: every task from T148 to T181 has stage/domain/capability = None (checked by script over ledger.jsonl). T158 is titled "Live walk-through ... observational, no pass bar, one hour cap" (L2635, D52) but now holds the whole of 00.1 (332 events, the largest task in the ledger after T10, T21, T20). My reading: that is the single largest source of the "two systems" feeling. 00.1 was never given its own task, stage tag, or contract entry.

Where the word "contract" differs (all four exist):
1. Ledger contract v1.0 + amendments A1-A6 (.ledger/contract/): rules about how the ledger and lifecycle work. This is what contract_check.py guards. It flags D55 (L3010) as an unrecorded process decision. My reading: D55 is a 00.1 scope decision, not a process rule, so it needs a "not a process rule" line, not an amendment.
2. 00 sec 5 "semantic data contract" (observation record) and sec 10 "output contract" (what an answer must contain, Pulse tuple (V, dV, N, C, U), "not a single aggregated certainty number").
3. live-trace contract v4 (T172, owner decision still open per session_start.py; digest V3 says a yes is on record at L2870).
4. 00.1 "contract" of rounds (standing rules 1-5).
If the owner means "the playbook's knowledge pipeline contract", the best match is 00 sec 8 (layers) plus sec 10 (answer contract). If they mean the ledger's, it is .ledger/contract/v1.0. They are different documents with different jobs (my reading).

## 1. Conflicts and duplicates (evidence)

1. Two ledgers: /workspace/ledger/ledger.jsonl (Fable method, `tools/ledger.mjs`) and knowledge_pipeline/.ledger/ledger.jsonl (`cp.mjs`). Different formats (the Fable one uses ev/T-0035 ids; the other L####/T###). CLAUDE.md says the Fable ledger is "not system-wide". Nothing points a reader from one to the other except CLAUDE.md. Not a bug, but unlabeled.
2. Two handoffs/trackers: GO.md (HOLD line 12-03 on top, body 11-26) versus the ledger. Digest V7: 5 of the owner asks in GO.md were not in the ledger until T179 was written (L3050). Three readers of GO.md by mtime (session_start.py:7, contract_check.py:14-15, /go command). Body of GO.md is stale: it describes the ladder as built and "PASS" and next steps a-f, while L3036/L3066 supersede part of that.
3. Competing layer vocabularies (five): 00 sec 8 (observation / assertion / ontology concept); owner's names (semantic / knowledge-relations / evidence, GO.md ask 2); Engine card (Macro-Pulse / Area / Understanding, services.md); 00.1 levels 0-11; ladder L0-L3 (draft section). Plus "Domain/Area/Capability" mean ontology rows in 00 and in the Engine tab but mean lifecycle buckets in contract v1.0 (domain D02 "Guideline and gold", capability "gate-scoring"). Same words, different meanings. playbook/design/terminology.md already lists many retirements (lane, level 0-4, staged window vs Area) but the contract is not covered by it.
4. Two sets of gates: ACCEPTANCE.md (R/D/M IDs, model factory) versus 00.1 per-round bars plus simulation/check-*.py (about 25 scripts) plus kit/live gates. 00.1 rule 3 says each round names its 00 stage, a bar and an outside truth, which is consistent, but ACCEPTANCE.md has no K-series for knowledge.
5. Duplicate lessons: knowledge_pipeline/LESSONS_LEARNED.md (90 lines) and .ledger/LESSONS_LEARNED.md (4 lines, differ). Digest V7: the second has no reader.
6. Stale pages: Engine tab last card L2350, STALE; Reading gates, solver, bitmobs, state, learned pages built 11-13 (session_start.py). services.md still lists "Knowledge pages (00.1, current work 2026-11-24)" with u1/ce1 that D56 hid.
7. Overlapping decision mass: decisions D34-D43 (hosted-spend, one-pass read), D56 and D57; spend caps D12/D35/D38/D43 disagree about which governs (T177).
8. Hold state: GO.md HOLD + 9 NEEDS YOU lines + 6 audit flags (T171,173,175,176,177,178 blocked 12 days; some answered by later decisions per the audit lines). D57 left them for the owner.
9. 00.1's own claim "One track, not two ... nothing here runs outside 00" is accurate in design, but the page, the ledger task, and GO.md present it as a separate system. The boundary text is right; the labeling is missing.

## 2. Working 00.1 methodologies to keep (evidence; do not stop)

| Keep | Evidence (ledger id, or file with command) | Caveat |
|---|---|---|
| Lexicons as data, with lexicons-off test (round E) | L3011 -> L3013 PASS; outputs identical on; `simulation/check-lexicons.py` | none stated |
| Unseen window with frozen parameters (round A, standing rule 1) | L3012 -> L3014 PASS on u1 | u1 was a single-event window, now hidden by D56; code and data stay |
| Stable development ids and history (round D) | L3015 -> L3016 PASS; `check-developments.py --area c1,mix` 19 of 19 (GO.md; `developments_history.py`) | real rebuild survival 83% (5/6) |
| Second source adapter (round C) | L3019 -> L3021 PASS, 64 items, 0 edits outside adapter; `source_adapters.py` | title-only text; C2 (L3023) unscored |
| Prediction-then-score discipline, frozen rule before the ECB+ statistic | L3018/L3020, L3024/L3039, L3040-L3043; note_guard, ledger_pairs.py report "none" unscored | none; this is what made the B FAIL trustworthy |
| Outside truth for developments (ECB+) | `simulation/check-developments-ecb.py`, L3020 FAIL kept as FAIL | the result is a keep: it stops the page claiming more than it can |
| Reader-goals + requirement-driven views (G1-G6, S1-S4) | 00.1 evidence block: Jev full-page test 24/24 and 22/22 vs 4-5 for a headline list (stated in 00.1; I did not open the run) | visual marks measured no gain over text; speed and recall untested |
| Concepts, triage, reinforced-precision, grounding checks | commits 3d472f6, c85478c; `check-concepts.py`, `check-triage-stream.py`, `check-reinforced-precision.py`, `check-agent-grounding.py` (c1 0.9412, mix 0.9296, u1 0.9191 per draft) | I did not rerun them (read-only, some need the bench) |
| Ladder structure with row-sum exactness (two piles, 15 bars) | L3031, L3034, L3035; `check-ladder.py`, `check-raw-complete.py` PASS | L3036 supersedes the "PASS" labels as proof of a better read; placement is a tie-break for 45/96 and 61/147 developments; page stays PROVISIONAL |
| Coverage-per-word measure | `check-coverage-per-word.py`, L3065 registered, L3066 FAIL | keep as a standing honesty check, not as a pass |
| Terminology work | `playbook/design/terminology.md` | contract words not covered |

Not working (keep as evidence, do not present as progress): developments vs headline-only on ECB+ (L3020, L3039, L3041, L3043), first screen shows no more anchors per word than a headline list (L3066), sub-concept hierarchy absent, compression about 1.0:1, "knowledge depth" does not exist across windows (GO.md honest limits).

## 3. Stale, superseded, exploratory

- Superseded: GO.md body "What is done" ladder PASS labels (by L3036), "Next a-f" (frozen by D57), u1/ce1/Across cuts as visible (D56), "Pulse five answers" as the headline for the Knowledge page.
- Superseded by the method: project_cpu_reader_plan (memory says SUPERSEDED by Fable method) and world-state/PLAN.md phases P0-P12 (2026-10-29), which still say "not started" on rows the loop has long passed. My reading: PLAN.md is stale as a status document; keep as a design note.
- Exploratory (keep, label): playbook/00.1 drafts v1/v2, audits, experts A-C, plan.html, 633 files in world-state, "structure-live" and article-* pages, clusters page (marked superseded in services.md).
- Duplicates: LESSONS_LEARNED x2; PRD v0_1 and v0_2; GO-history x3 (kept as history, fine).
- Stale pages: Engine tab and five working pages (above).

## 4. Round 1 - three idealistic reconciliations

### P1 owner / reader-goal view
Ideal: the owner opens one place and sees one story: "News in, knowledge out, a reader learns fast." The Fable CPU reader is the engine's replacement of Clef; the knowledge pipeline is the product; the Knowledge page is the product's face. One goal ladder: reader goals G1-G6 sit on top of 00 sections 8 and 10; Pulse answers are the headline; 00.1 is the lane that delivers the Knowledge face. One handoff page. Names the owner uses (semantic / knowledge-relations / evidence) get mapped once to 00 sec 8, in the glossary. The Knowledge page opens on the ladder and says PROVISIONAL.
Cost: needs owner words on layers (T179 ask 2) and the flow (ask 1).

### P2 evidence / contract-rigor view
Ideal: one ledger, one contract, one gate list, every claim traceable. Fold the Fable ledger into cp.mjs as a second journey, or at least cross-reference; add a v1.1 contract that brings the knowledge track in as its own journey (stage tags for 00 G0-G6, domain = ontology rows renamed to avoid the clash); add K-series to ACCEPTANCE.md; move T158 into one task per 00.1 round with its own stage/capability; mirror GO.md into the ledger so the viewer is the only tracker; run contract_check.py clean (record or dismiss D55).
Cost: releasing contract v1.1 is the owner's word (AGENTS.md rule 2); migrating the Fable ledger rewrites hash chains (not allowed by rule 1: never edit by hand); hard readers of GO.md and 00.

### P3 minimal-change / risk view
Ideal: change nothing that works; add labels, not moves. 24 files are uncommitted; most of the knowledge work is untracked; the HOLD says do not change page, 00.1, or the pipeline until the owner answers. So: write one new orientation file or one ledger decision (no edits to 00, 00.1, contract), tag the existing state in place (stubs, not moves), archive nothing yet, leave GO.md paths and the HOLD line first line intact, commit only when asked. Fix drifted state by rebuilding stale pages (CPU-only builders exist) only after the owner says.
Cost: leaves the two-names problem alive until the owner answers T179.

## 5. Round 1 challenges (each lens objects to the other two)

- P2 to P1: "One goal ladder" hides that Domain/Area/Capability mean different things in the contract and in 00. A glossary line is not a fix; the contract's own domain ids (D01-D08) would still collide in the viewer's Map and Engine tabs.
- P2 to P3: Labels without a tracker fix leave T158's 332 events as a hidden second pipeline. Stubs rot (LESSONS copy has no reader).
- P1 to P2: Folding ledgers and releasing a contract is cleaner for agents, but the owner does not read the ledger to get back in; they read GO.md and open a page. A cleaner contract is invisible to them.
- P1 to P3: "Change nothing" is not enough: the owner's real question, "how do I get back into the main pipeline", has no single answer today; a new file is needed or the confusion persists.
- P3 to P1: A single "one story" page is a new page; the owner's own rule (services.md) is no new pages. Reuse GO.md or the Engine tab.
- P3 to P2: v1.1 release and Fable ledger migration are irreversible-ish and block on the owner; the HOLD forbids acting before answers. Do the reversible parts first.

## 6. Round 2 - revisions

- P1 revised: use an existing surface. The orientation lives at the top of GO.md (the page the owner and /go already read) as one short map, not a new page. Layer naming stays a pending owner ask, but the map shows both names side by side.
- P2 revised: no ledger merge. Cross-reference instead (one line in each ledger header note or in CLAUDE.md). The contract v1.1 is drafted in a folder only when the owner chooses; meanwhile record two decision lines: (a) D55 is a 00.1 scope decision, not a process rule (clears contract_check.py), (b) 00.1 work is tagged in future by a new task per round under a "knowledge-area" parent, not T158. No change to v1.0 (hash-checked). Add the K-series to ACCEPTANCE.md only as a pointer to the 00.1 round bars.
- P3 revised: allow additive, reversible edits: a map block, two ledger decisions via cp.mjs, rebuild of stale pages with existing builders, close/park tasks only on owner yes. Archive moves only after reader fixes (digest V7 option 3).
- P1 to P2 again: tagging future rounds does not help the owner now; the top-of-GO.md map plus one ledger task "Reconcile tracks" does.
- P2 to P1 again: a map in GO.md creates a third copy of status; the map must be generated or point to ids only (task ids, file paths), not restate results.
- P3 to both: sequencing: first rebuild nothing; first answer owner asks; then touch pages. Compromise: the map and ledger lines are done in one turn; page rebuilds wait for the owner on T179 ask 1.

Residual disagreements (not resolved): (i) whether to later fold the Fable ledger into cp.mjs (P2 yes, P3 no, P1 indifferent); (ii) whether the Fable-method track A is still active at all (its ledger is idle since 11-12 and its step 3 needs human raters, which the owner has banned); (iii) release of contract v1.1 (owner's call).

## 7. ONE key recommendation

Treat the knowledge pipeline as ONE system with ONE spine, and label the rest as lanes, using only additive, reversible edits. The spine is 00 (design) + the ledger contract v1.0 (rulebook) + the loop in playbook 16 (how work runs). 00.1 is not a second system: it is the Knowledge-area lane that plugs into 00 G4/G5/G6 and §10, and its page is a view of the spine. Fable method (track A) is a separate goal on a separate ledger; keep it, but mark it idle.

### 7a. One-screen map (system -> role -> store -> entry page -> status)

| System | Role | Store | Entry page | Status |
|---|---|---|---|---|
| Fable method | CPU reader replaces Clef in the World engine | /workspace/ledger/ledger.jsonl (`tools/ledger.mjs board`) | /worldengine :8112; CLAUDE.md Goal | Idle since 11-12; step 3 needs raters (banned) |
| Knowledge pipeline spine (MAIN) | Design 00, rules .ledger/contract/v1.0, loop playbook 16, heads and Pulse answers | knowledge_pipeline/.ledger/ledger.jsonl (`node cp.mjs ...`) | Ledger viewer :18766 (Engine, Work) and Reading gates :8100/mockups/gates | Loop running per improvement-loop.json; Engine tab and gates STALE |
| 00.1 Knowledge lane | Developments, ids, lexicons, second source, ladder, Knowledge view | same ledger (task T158 today) | :8100/mockups/knowledge-raw (bench :18770) | Phase 1 PASS; ladder PROVISIONAL; HOLD D57 |
| Playbook 01-16 + kit + agentic | How to train and ship any CPU model | files; tools in kit/ | playbook/README.md | Stable reference |
| Exploration | Drafts, audits, mock-ups, GO-history | _remove/, GO-history-*.md, mock-up pages | none | Read-only reference |

### 7b. Clean-up actions, ranked (cost, reversal)

| # | Action | Cost | Reversal | Needs owner? |
|---|---|---|---|---|
| 1 | Put this map at the top of GO.md under the HOLD line (ids and paths only, no results) | 10 min | delete the block | GO.md is the owner's file: ask once |
| 2 | Ledger: one decision line "00.1 is a lane of the 00 spine, not a second pipeline; D55 is a scope decision, not a contract amendment" (clears contract_check.py D55 flag). Only via `cp.mjs`, with note_guard first | 5 min | later decision line supersedes | agent can propose; owner yes safest |
| 3 | Ledger: open task "Reconcile tracks" and, for new 00.1 rounds, one task per round tagged knowledge-area (leave T158 as history, no rewrites) | 15 min | close task | no |
| 4 | Write T171-T178/T179/T180 answers as one batched owner message, open-ended, with this map (already in the HOLD list); apply answers that are already settled by D56/D57 (audit lines flag T171, T173, T175, T176, T177, T178 as possibly answered) | 30 min | re-open task | yes, for the real asks |
| 5 | Layer glossary: one table in terminology.md mapping owner names, 00 sec 8, Engine card, 00.1 levels, ladder levels, and flagging the contract's domain/capability as lifecycle words | 30 min | git revert | yes (it is T179 ask 2; options in 00.1 draft sec 6) |
| 6 | Rebuild stale pages with existing CPU builders (Reading gates, solver, bitmobs, state, learned; Engine card via `cp.mjs engine` per services.md) | 1-2 h CPU, under cap | rebuild again | no hosted, no GPU; announce first |
| 7 | Merge the two LESSONS_LEARNED files (the 4-line one has no reader): point it at the other | 5 min | git revert | no |
| 8 | Archive/stub GO.md body, services.md u1/ce1 lines; fold readers first (digest V7 option 3) | half day | git revert | after #1-#5 |
| 9 | Optional: contract v1.1 drafting folder adding a knowledge journey and a K-series | days | delete folder; release is the owner's | yes |
| 10 | Optional: cross-reference or fold Fable ledger | days | n/a | yes; do not hand-edit chains |

Do not do: edit 00, 00.1, v1.0; stop any 00.1 check; arm the loop; change the page (HOLD says so until the owner answers).

### 7c. Get-back-in path (ordered)

1. Read: GO.md line 1 (HOLD), this map, then `python3 knowledge_pipeline/kit/live/session_start.py` (reports NEEDS YOU, audit flags, stale pages, unscored predictions; read-only).
2. Read: playbook/00 sections 1, 8, 10, 18; playbook/README.md "Words we use"; 00.1 (Boundary, Standing rules, round table); terminology.md.
3. Check state, read-only: `python3 knowledge_pipeline/kit/live/contract_check.py`; `python3 knowledge_pipeline/kit/live/health.py`; `cd knowledge_pipeline/.ledger && node cp.mjs ready`; view the page at :8100/mockups/knowledge-raw/index.html?src=trace:/workspace/demo/mockups/structure-live/runs-e2e-101 (step 5 Knowledge, Developments tab). The page stays PROVISIONAL.
4. Answer, in this order of unlock: T180 (developments grouping fix; recommend b then a per GO.md), T179 ask 1 (which flow is off), ask 2 (layer mapping), T171/T175 (defaults: 26-row seed PROVISIONAL, country grain), T178 weights (consensus hold), T176, T173, T177, T148/T42 (engine tolerance L2442).
5. Then the session may: apply #2-#7 above; rebuild stale pages; re-score the Knowledge page measures (V2-B again after a change, B2/B3 only under T180's decision); resume 00.1 rounds F, S under their written bars; G stays blocked by D1.
6. Only after T180 and the flow answer: touch the page (flow points 1-2 as before/after screenshots in _remove/, then live).

Blocked on the owner: T171, T173, T175, T176, T177, T178, T179 (six asks), T180, tolerance L2442. Not blocked: items 1-3 and 5-7 of 7b except those listed as needing yes.

### 7d. Unresolved objections
1. Is the Fable method still a live goal? (CLAUDE.md says yes; its ledger has been idle since 11-12.) Owner to say; I did not mark it dropped.
2. Whether the main spine's headline is "Pulse five answers" (T42, improvement-loop.json; 6 moved, 2 flat) or the Knowledge area (owner's 11-25/26 goal in GO.md). I treated both as the spine and the lane. If the owner means one headline, the map's wording changes.
3. Contract v1.1 and the Fable-ledger fold are the only structural fixes; both are the owner's calls and I did not recommend them now.
4. I did not rerun checks (read-only, bench not started); the "keep" evidence is ledger scores and file existence, plus one run of session_start.py and contract_check.py, which printed the outputs quoted above.
