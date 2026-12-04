# Complexity analysis of the join (what the reconnaissance did not do)

Captain `[F?]` (Fable 5.1; effort digit unknown), 2026-12-03. Counts come from Helper A `[H?]` (`scratchpad/plan-work/A-complexity-data.md`, grep/wc, labelled "(mine)" there), states from `val-H2-state-machine.md`, component edges from `val-H4-component-edges.md`. Nothing here was run except read-only greps and local MM3. HOLD D57 stands.

Terms. **Join point**: a file, store or number that both sides touch. **Fan-in / readers**: files that read it. **Fan-out / writers**: files that write it. **Reversible**: undone by `git checkout`, delete or re-generate. **Irreversible**: a chained or sealed record (an edit breaks a hash chain; a deletion of a git-ignored folder cannot be restored). **Critical path**: the longest chain of steps that must run in order.

## 1. The graph: components x engine fields x states

| Axis | Size | Source |
|---|---|---|
| Components (run-time side) | 13 in `contract-v2.0-draft/components.yaml` (source-intake, field-crosswalk, router-decider, heads, evidence-record, identity-join, consolidation, sighting-store, developments, concepts, resource-state, pointers, world-engine consumer) | Helper B lint: "13 components, 33 gates" |
| Engine fields | 329 = 328 keys (`classify.py:12-23`, rules_v2) + country | `crosswalk/K01_check.py`: rows 329 |
| Pulse fields the decider routes today | 5 (`rust_decider/fields.json`: story_type, topic, change, size, traits) + 5 different ones in `fields_read.json` | A §3 |
| States a window or the record can be in | 8: cold (no folder / no journal / new ledger project), empty window (0 articles), partial window (slow stopped at deadline, 761/904 in runs-e2e-102), failed step rc=3 (consol cap vs align ratchet, both labelled "failed"), rerun on same folder (overwrites sealed output in place), HOLD (not enforced in code), rollback, cut-over switch (shape A / B) | H2 groups A-D |
| Join points | 9 (table below) | A table 1 |

The join is not 13 x 329 x 8 = 34,216 cells to hand-check. It is 9 join points, each with a measured fan-in, fan-out and reversibility; the 329 fields hang off ONE of them (the crosswalk) and the 8 states off TWO (the ledger and the sealed windows). That is why the plan can be executed in rounds of under an hour.

## 2. Join-point table (compact)

| # | Join point | Readers | Writers | Reversible | Checks that read it (of 21 `simulation/check-*.py`) | Coupling (mine) |
|---|---|---|---|---|---|---|
| 1 | Research ledger `.ledger/ledger.jsonl` via `cp.mjs` | 18 (6 via read verbs, 12 read the file directly) | 15 files call write verbs (`chain_windows.py:187`, `run_round.py`, `ledger_sync.py:23`, `engine_history.py:83`, `gates_auto.py:20`, `score_version.py:103-104`, `monitor_pages.py`, 4 `build_expert*.py`, `loop_driver.py`, `p6_pilot.py`, `field_check_run.py:33`, `note_guard.py`) + `cp.mjs` itself | **No**: SHA-256 chain per line (`cp.mjs:115`, `engine.mjs:4`); a fix is a new line | 1 (`check-alignment.py:16`) + 4 outside the 21 | 40 files name the path (`scratchpad/ledger-path-files.txt`); shape B touches all 40, shape A touches 0 |
| 2 | Viewer side files (`runs-live/*.json` 7 writers / 5 readers; `runs-history.jsonl` 2/3; `phases.json` 0 writers found / 1; `training/training.json` 2/2) | 11 | 11 | Yes (tracked, rebuilt) | 0 | Missing path reads as empty, no error (`cp.mjs:251,:258,:266`): blank tabs look like "fine" |
| 3 | Routing numbers: `rust_decider/fields.json` (thr_permille 700; 1 reader), `fields_read.json` (700, different field list), `runs/pulse/field_table.json` (29 readers, no threshold, git-ignored), `decider.py` (6 importers, threshold passed in), `route.py` (own copy of the rule `:23-27`, 0 importers), Lean generator literal 700 | 36 | 2 (`route.py:57` writes field_table; hand edits) | Yes (except field_table: regenerate) | 1 (`check-parts.py`) + Lean replay in `pipeline_check.py`, `check-alignment.py:259` | Values agree today (700 everywhere); field lists disagree; **no check compares the files** (MM3-0790 q11 p0.05, q14 p0.01; A grep) |
| 4 | Env flags read by `live_trace.py` (13 names) and `live_trace_v4.py` (+2 literal +5 `LT_V4_*`) = 20 | 2 | set by `chain_windows.py:159-160` (6 names); the other 14 are set by nobody found | Yes (environment), but a flag changes what the sealed window records | 6 of 21 read live_trace | 32 `LT_V4` combinations, 4 timed (L2898); the brief's "19" and the file header's "15" are both wrong: 20 (A §4) |
| 5 | Engine key set `probes/persona/rules_v2/*.csv` | 54 files name the sources; 46 `.py` name `rules_v2`; 12 import `classify` | `build_rules.py` + hand edits | Files yes; results recorded against a key set no | 0 of 21 (`pipeline_check.py`, `t140_evidence_check.py` outside) | 328 vs 148 depends on `WE_RULES` (`service.yaml:120`); `classify.py:70-71` raises on a missing key (no absent path; MM3-0769 missing 0.40/0.15/0.02) |
| 6 | Decider import (`decider.py`) | 6 (`jev_wire.py:7`, `analyze2.py:7`, `trace_articles.py:5`, `check_analyze2.py:4`, `pipeline_check.py:8`, `check-alignment.py:259`) | 0 | Yes | 2 | Lean mirror checked by 160 vectors (`route.py:33-34`); `Routing.lean`, `BitMobFlow.lean` route have no Python check (H4 E15) |
| 7 | Sealed window outputs `demo/mockups/structure-live/runs-e2e-*` (8 folders) | 12 of 21 checks + `raw-units.py` | 3 (`chain_windows.py` 12 calls, `live_trace.py` 16, `slow_consolidate.py` 11) | **No**: `chain.jsonl` lines chained (`live_trace.py:349`); folders git-ignored (`.gitignore:86`); `slow_consolidate.py:25` overwrites in place (MM3-0774 goal p0.15) | 12 | Any I7/I8 change here is tested only by K02/K03 replay equality |
| 8 | Lexicons `lexicons.json` (8 readers, 0 writers found) and `resource_truth.py` KEYMAP (`:14`, 1 reader; a second KEYMAP in `build_qualify.py:60`) | 17 | 0 | Yes | 3 + 3 | The one scored outside check (L2885, chance) depends on KEYMAP words (M10 moves them to data) |
| 9 | Contract ids (D01-D08, Q01-Q29) outside `.ledger` | 6 real code files (`gates_auto.py`, `score_version.py` Q25/Q26, `engine_history.py`, `expert1_runtime.py`, `check-truth.py`, `build_chapter11.py` prose) | - | Yes | 1 (`check-truth.py`) | Low: v2.0 keeps every id, so these files need no change (Helper B replay: 3,066 lines, 0 refusals) |

Checks: 21 files, 3,198 lines (`simulation/check-*.py`); the wider union with `kit/live/*check*` and `projects/world-state/*check*` is 43 files, 3,833 lines. None of the 21 reads the viewer files or the engine key set (A).

## 3. What each change touches (files / modules), and whether it can be undone

| Change | Files touched | Reversible | Evidence |
|---|---|---|---|
| Contract v2.0 release (both shapes) | 1 folder (`.ledger/contract/v2.0/`, 21 files fingerprinted in the copy test) + 1 `release.yaml` | **No** once released ("a change is a new version, never an edit", `cp.mjs:59`); before release: delete the folder | Helper B: `released v2.0: 21 files`; `check` 3,066 lines, 0 refusals |
| `component` task field | 0 files to carry it (engine keeps extra fields, AGENTS.md "Add a field"); 1 (`cp.mjs:229` LINE_VERBS.add) to flag it; 1 (`engine.mjs`) for the soft `unknown-component` rule + 1 test | Yes (git) | AGENTS.md |
| `who` rule allowing `?` | 1 (`engine.mjs`) + 1 test + `rules/ledger.yaml` (in v2.0) | Yes | 19 distinct `who` values exist (Helper B), not 8 as the brief said |
| Shape A: enforce no-acceptance / no-steps | 0 files; 2 decision lines; 6 stepless tasks (T171, T173, T175, T176, T177, T178) must be dropped and refiled | Lines: no (append-only) | `engine.mjs:166` soft no-steps; H1 |
| Shape B: new project + `LEDGER_PROJECT` | 40 files name `.ledger` (15 writers, 18 readers, 7 name-clashes or config) + `service.yaml:191` + a freeze guard in `cp.mjs append` | Code yes; the new project's lines no | `ledger-path-files.txt`; `cp.mjs:298-299` already parses `--project` |
| Crosswalk data file | 0 code files today (nothing reads it yet); 1 new spec file + generator | Yes (delete) | `crosswalk/gen_crosswalk.py` |
| Tool arm in the replay harness (I4) | 1 script (`p0a_router_tolerance_d.py`/`t215` pattern) + `decider.py` source field + disagreement row (H4 E1-E2) | Yes (git) | `decider.py:7-13` one source per call |
| Absent-key policy in the engine | 1 (`classify.py:70-71`) and the live service behaviour | Yes (git) but an **engine change** (CLAUDE.md step 5: owner's yes) | MM3-0769 |
| `chain_config.json` replacing env flags (I9) | 2 files read flags; 1 sets them; 6 checks read live_trace | Yes; verified by K02 replay equality | A §4 |
| Sighting store writer (I7) | 1 (`slow_consolidate.py`, one append) + readers `developments_v0.py`, `ladder_v0.py` | Writer yes; the append-only log: delete by literal path | H2: needs a refuse-without-`--force` guard first |
| Routing agreement check | 1 new script; 0 edits | Yes | MM3-0790 |

## 4. Critical path and what runs in parallel (dates-free)

```
 OWNER signs decisions 1 (shape), 2 (words), 4 (HOLD scope)            OWNER signs 3 (engine unit + pass rule + absent-key yes)   OWNER signs 5 (ledgers, consumers)
            |                                                                      |                                                  |
            v                                                                      v                                                  v
 I-pre record D-lines (needs 4)  -->  I0 bridge notes  -->  I1 contract draft + crosswalk (DONE as drafts; lint on copy)  -->  V1/V2 replay+negative control on copy (DONE)
            |                                                                                                                         |
            +--> shape A: void-marker notes, D1/D2 enforce, drop-and-refile 6 tasks (I2a)     shape B: I2b carry dry run (script) --> I3 LEDGER_PROJECT in 40 files + freeze guard + viewer --project
            |                                                                                                                         |
            +-----------------------------------------------------------------> V9 dry run on copy, V10 rollback  -->  I11 owner releases v2.0 (`node cp.mjs release v2.0 --by <owner>`) -> cut-over
 PARALLEL (frozen files, no ledger shape dependency): I4 tool arm (needs 3)  |  I5 per-key TPR/FPR (needs 3)  |  I6 repeat census (free_to_run)  |  I9 chain_config + K02 (code, needs HOLD lift by name)
 AFTER HOLD lift by name and decision 4 path: I7 sighting store (K03)  -->  I8 warm replay + cache  |  I10 condition atomic fields, label-checkers, earn-a-row
```
Critical path (mine): decisions 1+2+4 -> I-pre -> I2 -> I3 -> V9/V10 -> I11. Six steps, each under one hour of CPU; the owner's three signatures are the only waits. I4-I6 and I9 run beside it; I7-I10 after it. No step on the critical path needs the GPU, a hosted call or the bench.

## 5. The five riskiest join points, one mitigation each

| # | Join point | Why riskiest | Mitigation (one, concrete) | Evidence |
|---|---|---|---|---|
| 1 | Ledger chain + HOLD (join 1) | Irreversible appends by 15 writers while HOLD is only text: `loop_gate.py` has one caller (`backlog.py:36`); `run_round.py` and `chain_windows.py` never call it | Decision 4 names what may write; `run_round.py`/`chain_windows.py` call `loop_gate.py` (one import each); the quiesce list in the runbook is the 15 writers above | H2 group C; MM3-0781 q13 p0.46 (plan writes under HOLD) |
| 2 | Contract id set (join 9 + `unknown-space` DAY_ONE) | One missing old id refuses every verb; only 11 of 12 capability ids are replay-critical today, so a mistake can hide until a line uses it | V1 (3,066 lines, 0 refusals) and V2 (removed id refuses at line 2 / 1188) on a copy before the owner's release; release is the owner's word | Helper B §4-5; `engine.mjs:24,95-98` |
| 3 | Sealed windows (join 7) | Irreversible, git-ignored, read by 12 of 21 checks; `slow_consolidate.py:25` overwrites in place with no guard; a dead runner leaves children writing | `slow_consolidate` refuses an output dir with a manifest unless `--force`; copy the window before I7; K02/K03 replay equality before and after | H2 group B; MM3-0774 |
| 4 | Engine key set + absent key (join 5) | 54 files; 328 vs 148 by env; `classify.py:70-71` KeyError on a missing key; any absent-key policy is an engine change needing the owner | K01 asserts `rules=rules_v2` and 329 rows (done: `K01_check.py` exit 0); decision 3 carries the absent-key ask; a replay test feeds one missing key before any live change | A §5; MM3-0769; `crosswalk/K01_check.py` |
| 5 | Routing numbers (join 3) | The one number (700) lives in 4 places plus a Lean literal; `route.py` carries its own copy of the rule; `field_table.json` is git-ignored with 29 readers; no check compares them | One check script asserts fields.json == fields_read.json threshold == Lean literal and that `field_table.json` field list == fields.json; pin `field_table.json` sha in the component card | MM3-0790 (standard, SPLIT: q11 0.05, q14 0.01, q4 0.14 agree with grep; q1/q12 contradicted by `route.py:36`) |

Sixth, shape B only: the 40 path files and the viewer's silent blank tabs (join 2). Mitigation: V9 dry run with `LEDGER_PROJECT` pointed at a copy, `/data` asserting the four side files exist.

## 6. What this analysis does not show
It counts references, not behaviour: no check script was run; a path reached through a variable is missed (A "Not verified"). Writers for `phases.json`, `fields.json`, `lexicons.json` were not found. The 13 components are Helper B's reading of the plan, not a ledger fact. MM3 evidence here is two standard-depth runs (MM3-0790 routing, MM3-0781 plan text) and one quick prior run (MM3-0769, MM3-0774 from the recon); everything else is grep.
