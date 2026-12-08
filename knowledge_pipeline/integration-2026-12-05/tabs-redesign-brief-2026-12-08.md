# Tabs redesign brief (2026-12-08)

Designer brief for the ledger viewer (`knowledge_pipeline/.ledger/viewer.html`), eight tabs after Story. Read-only design: nothing was built or changed. Sources: `tabs-alignment-findings-2026-12-08.md` (IDs C, Q, S, L below), `tabs-integration-plan-2026-12-07.md` (plan P1 to P5), viewer.html code, and the live routes `/data`, `/ops`, `/training` on :18766 read on 2026-12-08 about 04:35 UTC (keys and counts only, no article text). Counts drift: the findings say 209 tasks, `/data` now says 214. Every number below is "as read today"; the build must take it from data, never type it in.

Words used here (defined once):
- **Run time**: the seven stages that read news: Read, Understand, Extract, Connect, Knowledge, World state, Decision.
- **Build time**: the seven stages that make the pipeline: Frame, Define, Teach, Train, Prove, Ship, Learn.
- **Step**: one program in the chain (24 today, e.g. `facts`, `decider`). **Gate**: a Q-numbered quality check from the contract (49). **Window**: one batch of news items read by the chain (latest: 105, 78 items).
- **Measured against** (`truth_source`): what a gate's pass is compared with. `outside-gold` = public truth set; `agreement` = models agreeing with each other; `validator` = a structure check (file shape, counts); `replay-equality` = same answer twice; `none-PROVISIONAL` = nothing yet.
- **Older consumer**: Clef, World Engine, Pulse, the 328 questions, the first engine card. Reference only.

## 0. The shared pattern (all tabs match Story)

Story (`story()`, viewer.html:394-426) is the model. Every tab is built from the same five parts, in this order, top to bottom.

```
[1 HEADER LINE]  one sentence of facts, each number from data, with its source and date
[2 STAGE-ROW TABLE]
  Stage        | What it does          | Live          | Checks (hover)          | Gap
  Read         | capability names      | 0 of 0 steps  | Q.. ✓  Q.. ✗            | No live step yet
  ... 7 run-time rows, always all 7, in contract order ...
  Build time: Frame 1/1 · Define ... (one line; click to open the 7 build rows)
[3 GAP LINE]     inside each row, last column, amber when something is missing
[4 ONE-CLICK]    row click opens the side sheet (more detail, never the only place a fact lives)
[5 HISTORY FOLD] one <details> at the bottom: "Older consumer, reference only: <what> (<count>)"
```

Rules for the parts:
- **Header line**: facts first, no adjectives. Every date and count from data (fixes Q15: banner dates are literals today). If the source is a small window (under 100 items, `/ops` `window.small`), say so in the line.
- **Stage-row table**: one row per run-time stage, always seven, even when empty ("nothing silently lost"). Order: stage, then domain, then capability, top down. Build stages sit in one line under the table with counts, click to open. Column set is fixed per tab, never more than five columns.
- **Chip with hover**: `Q34 ✓`. Symbols: ✓ pass, ✗ fail, ? unsure, – not measured. Colour adds one more fact: grey-outlined when the pass is measured against `validator`, `replay-equality` or `agreement`, solid only for `outside-gold` (fixes Q3, Q4: a structure pass must not look like an outside-truth pass). Hover text, always the same four parts: value, measured against, age, task. Age over 14 days is shown in the chip as a faint suffix (`34d`) (fixes Q5).
- **One meaning per word**: "thin" means only "passed by less than the margin in quality.yaml"; gates with no margin key show "margin not set" (fixes Q7). "Unsure" comes from data, not a hard-coded set (Q6: `UNSURE = new Set(['Q36'])` at :782); until data carries it, every count that skips Q36 must also skip it in the stage row (Story :400 already does; Quality stage row and funnel do not).
- **Gap line**: plain words, what is missing and the count, e.g. "3 of 7 steps deferred (claims_v1, identity_g4, contradictions)".
- **History fold**: one per tab, at the bottom, closed. Its summary line carries the count, so the owner sees that something is there.
- **Glossary**: one shared list of terms (today `TERMS` lives inside `engineView`, :647). Every dotted term on any tab uses it.

Shell elements on every tab (decided once, here):

| # | Element | Data | Value (question answered) | Disposition |
|---|---|---|---|---|
| H1 | Rail: brand, contract version, 9 tab buttons with badges (Live count, Work needs-you, Quality bars lowered, Rules warnings 13) | `D.name`, `D.contract`, `D.counts.needsYou`, `D.warnings.length` | Where am I, and which tab wants me? | KEEP. Rules badge counts rules, not warnings to act on (L15): change to "rules that could become strict" or drop the badge. Work badge must equal Story "Needs you" (S12). |
| H2 | Rail foot: pulse dot, "Updated n ago", ledger lines | poll state, `D.lines` | Is the page live? | KEEP |
| H3 | Page title and one-line subtitle per tab | `sub` map :909 | What is this tab for? | KEEP; rewrite each to the header line of its tab (below). Map/Work subtitle "14 stages" wording fixed (L14). |
| H4 | Health line (border colour, "checked n min ago", progress, last flags) | `D.live` job `health` | Is the machinery healthy? | KEEP, but the "2 jobs failed in 24 h" flag counts jobs retried and done within a minute (L6): show "2 failed, both retried and done" when a done row for the same job follows. |
| H5 | Alarm strip "Off the rails?" | `alarms()`: stuck tasks, generic filing, no heartbeat, stale jobs | Is anything off the rails? | KEEP when it has items. When empty, MERGE into H4 as one word ("no alarms") instead of a full card (saves a row on every tab; nothing lost). |

## 1. Engine

Today the tab is the older consumer's engine card (ledger L2350, 2026-11-12): layers "Macro / Pulse" (7 fields), "Area" (2), "Understanding" (3), judged by agreement with the older teacher. Plan section 1: "Engine: No" (not merged). Findings Q14, Q15, C11.

### 1.1 Inventory (`engineView`, :606-779)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Banner card | "Older consumer, reference only ... recorded on 2026-11-12 ... window 105" | literal text :765 (Q15) |
| E2 | Title card header | engine name and version, "reads a ..." | `engine.card.name`, `.version`, `.domain` |
| E3 | Ready line | "Ready: <fields>" and "Not yet: n of m" | `verdict()` over `engine.measures` gate Q25 |
| E4 | Field strip | one coloured bar per field, hover verdict | same |
| E5 | "Ready rule" fold | rule text | `card.rule` |
| E6 | Plain-words card | blocker sentence + 7 rows (field, verdict pill, kind, line) | `card.plain` |
| E7 | Tile "Typical read" | ms p50, p95, one CPU thread | `measures` gate Q28 `ms_p50`, `ms_p95` |
| E8 | Tile "Memory in use" | GB peak, model and encoder MB | Q28 `ram_mb_peak`, `file_mb`, `onnx_mb` |
| E9 | Tile "Hardware" | CPU only, load seconds | Q28 `load_s` |
| E10 | Tile "Fields you can rely on" | ready / partial / not yet / later counts | `verdict()` |
| E11 | Speed caveat line | stalls note | Q28 `stalls` |
| E12 | Layer sections (3) | header (name, Building now / Later phase, asks) + field table: Field, Status + consensus, Now to target bullet chart, Working, Not working, Next step | `card.layers[].fields`, Q25 |
| E13 | Field row detail (click) | fit block, what, why, baseline, target, gap, 95% range, items, top-1, answers, challenger, pattern, recipe, alpha, same-voter, Sonnet vs Haiku, unanimous, split, reading kind, trend sparkline by version | field + Q25 + `fit` |
| E14 | Reach rows | "finds real cases" share vs bar, with detail | `field.reach` measures |
| E15 | Consensus table "do the labels hold up?" | per field: verdict + measure columns, then definitions | `card.fitness.measures` |
| E16 | Fit table | per field: four fit tests, then definitions | `card.fitness.fit_tests` |
| E17 | "How the checks were checked" table | source, Lean proof, MM3, planted bugs | `card.fitness.verify` |
| E18 | Assumptions fold | list | `fitness.assumptions` |
| E19 | "Notes and the third system" fold | Clef note + notes | `fitness.clef`, `fitness.notes` |
| E20 | "Scored against consensus" fold | guess %, v5-leaf %, v6b %, voters split | `card.consensus` |
| E21 | Next decision card | headline, who, ask, detail fold | `card.next` |
| E22 | "What changed (41)" fold | change titles with Win / Fixed / No gain / Trying tags | `card.changes` |
| E23 | Glossary fold | about 30 terms | `TERMS` (code) |
| E24 | "How it works and why" fold | two paragraphs | `card.how`, `card.why` |
| E25 | "What we tried instead" | 6 groups, verdict, ledger line, tests fold | `card.tried_groups` |

### 1.2 Value
- E1: Is this the pipeline? (answers "no"; needed only while the old card is on the front). E2-E6, E10, E12-E22, E24, E25: How good is the older engine's field reading against its older teacher? This decides nothing for the seven-stage pipeline (Q14: the card says per-kind heads have "nothing calls it yet" while the live chain runs `condition`; C11: the live decider's field table is the Pulse layer).
- E7-E9, E11: How fast and how big is a read on CPU? Useful question, but measured on the older engine, not on the seven-stage chain.
- E23: What do these words mean? Useful, but scoped to one tab.
- **No question for the current pipeline**: E2, E3, E4, E5, E6, E10, E12-E22, E24, E25.

### 1.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | REMOVE from front (replaced by the history fold summary line) | Q15 literal dates; no-legacy rule |
| E2-E6, E10, E12-E22, E24, E25 | FOLD into "Older consumer, reference only: first engine card, 2026-11-12 (12 fields, 41 changes, 6 tried groups)" exactly as rendered today | plan section 1 "Engine: No"; Q14; C11 |
| E7, E8, E9, E11 | FOLD with the card, and on the front show the live window speed instead; memory row on the front says "not measured on the seven-stage chain" | Q28 readings are from the older engine; live speed exists in `/ops` |
| E23 | MOVE to the shared glossary (section 0); older-only terms (Krippendorff bands, Snorkel, Sonnet vs Haiku) stay inside the fold | section 0 rule |

### 1.4 Proposed front: "What the chain produces, and how good each output is"
Purpose: the drill-down from a Story row. Story says per stage "how many steps run"; Engine says per capability "what output, from which steps, how often it answers, and what it is measured against". Order stage, domain, capability.

```
HEADER: Window 105 (78 items, small window, 2026-12-07): 17 of 24 steps ran. 15 run-time capabilities in the contract:
        N have a running step, M have none. 0 outputs are measured against outside truth on this window.

Stage / capability          | Steps that make it (hover: outcomes, median ms) | Answers            | Checks (hover)   | Gap
READ                        |                                                  |                    | Q.. Q.. Q..      |
  source-intake (v2 must)   | none                                             | –                  |                  | No chain step (C5); adapter on 0 of 78
UNDERSTAND                  |                                                  |                    | Q.. Q.. Q33?     |
  item-classification       | windows 78 · topic_landing 38/78 · condition 70/78 | topic 68%, type 88% |                  | 4 steps not attached (time, novelty, ...)
                            | place_student 50/78 · area_function · domain_rollup |                  |                  |
EXTRACT
  structural-scan           | scan_dates 78 · span_rules 56 · place_linker 62  |                    |                  |
  assertion-extraction      | facts 78 · claims_v1 deferred 78                 |                    | Q34 ✓(grey)      | claims deferred on 78 of 78 (C3)
  entity-resolution         | ner_fewnerd 78                                    |                    |                  |
CONNECT     evidence-alignment, ontology-evolution  (identity_g4, contradictions deferred 78 of 78)
KNOWLEDGE   developments, concept-ladder           (structure_pack 78; novelty not attached)
WORLD STATE resource-state, relevance-ranking (later) | none | – | Q.. ✗ | No chain step
DECISION    decide-or-abstain  | decider 78 | 156 of 468 answers carry a reason (33%) | Q41 ✗ | Pulse field table inside (C11)
            answer-render, meaning-projection (later), reader-state (later) | none | – | | No chain step (C4)
LAST ROW    Steps no capability promises: windows, place_student, tags_bundles, independent_counter,
            capability_list, domain_rollup (C13) -- shown, not hidden
Build time: one line, click to open (capabilities with tasks, no steps)
FOLD:       Older consumer, reference only: first engine card, 2026-11-12 (E2-E25 as today)
```
- Zero clicks: every run-time capability, its steps, answer share, gate chips, gap.
- One click on a capability: side sheet with its contract definition, goals and acceptance, the step list with full outcome counts (ran / empty / abstain / not attached / deferred) and medians, the gate history, and the Training row for each model step (link).
- Data today: `/ops.stages` (24 steps: kind, outcome counts, median ms), `/ops.window` (topic and story-type answered shares), `/data.journey` capabilities (name, definition, tier, goals), `/data.gates`.
- Data that does not exist today, shown as "not measured" or "not served": (a) a step-to-capability map: the contract capability files hold `files:` lists (15 of 27), but `/data` does not serve `files`, `measured`, `truth_source` or `status` per capability; build needs either a replay change in cp.mjs or a one-time draft map (like `STEP_STAGE` :389, which is itself a draft with 7 doubtful steps, C6). (b) per-step quality: no gate is per step, so the "Answers" column is coverage, not correctness, and is labelled "answered, not checked". (c) memory and load time of the seven-stage chain: "not measured".

### 1.5 What would be lost, and questions
Lost: nothing. The full older card moves into the fold unchanged; the speed tiles move with it and the front shows the live window speed. The Engine glossary becomes the shared glossary.
1. Is this correct: Engine should become "what each run-time capability produces, from which steps, how often it answers", and the first engine card goes whole into the older-consumer fold?
2. Is this correct: until a reviewed step-to-capability map exists, Engine may show the draft map with a "draft map" chip on every row it uses?
3. Is this correct: the "Answers" column shows coverage only and must never be coloured green, because no step has a correctness reading of its own?

## 2. Live

A neutral job monitor (plan section 1). Problems: the Active count is three permanent services (L3), the improvement-loop row points at an unrelated task (L4), history counts 595 automatic `auto-*` rows (L5), the Phase column is from the October phase list, not stages (plan P2).

### 2.1 Inventory (`liveView`, :321-338, `runTable` :281-306)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | "Active (n)" header | count of active jobs | `activeRuns()` over `D.live` (4 rows: health, improvement-loop, poller, sweep; health excluded) |
| E2 | Active table | Phase, Job, State, Progress, Cost, Updated, Why, Where, Succeeds if, Then, You | `D.live[]`, `D.phases` via `phaseOf` |
| E3 | Stale marking | red "no update" when past the promised interval | `every_s`, `updated` |
| E4 | "History (total)" header | 1190 finished runs | `D.historyTotal` / `/history` |
| E5 | 14-day bar strip | finished per day: done, failed, other | `D.byDay` |
| E6 | Filter chips | where (places) and outcome (all, done, failed, stopped, lost) | `/history?where&outcome` |
| E7 | Day-grouped history table | Phase, Job, State, Cost, Ended, Why, Where, Succeeded if, Result | `D.history` / `/history` rows |
| E8 | "Load more (n older)" | paging, 30 at a time | `/history` offset |
| E9 | Row click | opens the task sheet | `r.task` |
| E10 | Rail badge | active count, amber if stale or failed | `liveBadge()` |

### 2.2 Value
- E1-E3, E10: Is anything running, stuck or spending money right now? (E1 answers it wrongly today: 3 always-on services counted as active work, L3.)
- E4, E5: Are runs finishing, or failing more than usual? (E4 and E5 include 595 automatic rows, L5.)
- E6-E8: What happened to a run I care about?
- E9: Which task owns this run?
- Phase column (in E2, E7): no question; phases are the October plan (8 of 14 dropped).

### 2.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | KEEP, count real jobs only; services MOVE to one line under the header | L3 |
| E2 | KEEP; Phase column REMOVE, replaced by Stage (from the task's stage, "no stage" chip otherwise); for window jobs add window number and chain version | plan P2; S6 |
| E2 improvement-loop task cell | KEEP the row, hide its task link and say "service, no task" | L4 |
| E3, E8, E9, E10 | KEEP | – |
| E4, E5 | KEEP; split the count: "1190 runs: 595 automatic retries (shown on request), 595 others" | L5 |
| E6 | KEEP; add one chip "automatic retries" (off by default) | L5 |
| E7 | KEEP; mark a failed row followed within 2 minutes by a done row of the same job as "failed, then retried and done" | L6 |

### 2.4 Proposed front
```
HEADER: Now: 0 jobs running. Services on: health (3 min ago), poller, sweep, improvement loop (since 2026-11-09).
        Last 24 h: d done, f failed (r of them retried and done within 2 min). Automatic retries: 595 recorded, hidden.

RUNNING NOW (empty state: "Nothing running. Last finished: <job> <state> <ago>.")
  Stage | Job | State | Progress | Why | Succeeds if | Where | Cost | Updated | You
  (Why and Succeeds if truncated to one line; hover shows full text)

FINISHED  [14-day strip]   chips: where ... | outcome ... | [ ] automatic retries
  2026-12-07 · 9
  Stage | Job | State | Ended | Result | Where | Cost        (Why and Succeeded if on hover / row click)
  ... newest 3 days shown, "Load more" for older
FOLD: Older consumer, reference only: runs tied to the October phase plan (count), with their phase names
```
- Zero clicks: running jobs with stage and owner action, services in one line, last 24 h outcome, retries separated.
- One click: task sheet (steps, history, evidence); hover gives the full why and success text.
- Data today: all of it (`D.live`, `/history`, `D.byDay`, task `stage`). Window number per job: only where the job row names the window; otherwise "window not recorded" (L13: opkp.py hard-codes task T202 for window runs, so the task link of a window job can be wrong; show the task id with a "task as recorded by opkp.py" hover).

### 2.5 What would be lost, and questions
Lost: the Phase column on the front. Justified: phases are the October plan (S6, plan P2); the phase name stays in the fold and in the task sheet.
1. Is this correct: the three always-on services (poller, sweep, improvement loop) are shown as one "services on" line and not counted as running work?
2. Is this correct: the 595 automatic `auto-*` rows are hidden by default behind a chip that shows their count?
3. Is this correct: a failed run followed within 2 minutes by a done run of the same job is shown as "retried and done", not as a failure, in the header count?

## 3. Map

Structure is merged (stage, domain, capability from journey.yaml), but counts disagree: stage headers count tasks by stage, rows by capability (S2); the subtitle double counts unplaced tasks (S3); completed-not-judged is painted like waiting (S4); dropped tasks are hidden with no note (S5); some tasks appear on no sheet (S11); tier appears only when a capability has no tasks (S14).

### 3.1 Inventory (`mapView` :429-443, `capSheet` :843, `stageSheet` :852)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Subtitle | "Not in any row: n with no stage and no capability, n with a stage only" | `sub.map` :909 over `D.tasks` |
| E2 | Legend | Passed, In progress, Needs review or stalled, Blocked or failed, Ready, Waiting | static |
| E3 | Stage header (14, collapsible) | chevron, name, goal, colour bar, passed/total | `D.journey[]`, `tasksIn('stage')` |
| E4 | Domain heading | domain name | `journey.domains[]` |
| E5 | Capability row | name, one square per task (hover id, title, label), heat bar of passed share, passed/total or tier | `tasksIn('capability')`, `cp.tier` |
| E6 | Capability sheet | crumb, name, tier, confirmed, definition, goals with acceptance and their tasks | `CAP[]`, `goals[].tasks` |
| E7 | Stage sheet | name, question, goal, per domain: capability rows with bar and counts | `STG[]` |

### 3.2 Value
- E3: How far along is each stage in work done? (Answers a mixed number today: S2.)
- E5: Which capability has work, and is it passing? (Squares answer "which tasks"; the heat bar answers "how many passed", which is 0 for every run-time capability because no task there is judged, S8, L14.)
- E6, E7: What does this capability or stage promise, and which tasks serve it?
- E1: How many tasks are not on the map? (Wrong today, S3.)
- E2: How to read the colours. "Confirmed" and "tier" on E6 have no definition on the page (plan section 1).

### 3.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | MOVE into the header line, with the correct split: neither, stage only, capability only | S3 |
| E2 | KEEP; add "Done, not judged" as its own colour, and "Dropped" | S4, S5 |
| E3 | KEEP; run-time 7 first in a table, build 7 in one line under it (click opens); header counts and row counts reconciled by an extra row "in this stage, no capability: n" | S2, S3 |
| E4 | KEEP | – |
| E5 | KEEP; tier chip always shown with its meaning in hover; dropped tasks shown as a struck square with count | S5, S14 |
| E6 | KEEP; list every task with that capability, also those with no goal (T83 to T88), and dropped ones under a "dropped" sub-heading | S5, S11 |
| E7 | KEEP; sum by stage, not only by capability | S2 |

### 3.4 Proposed front: "Where the work sits, stage by stage"
```
HEADER: 214 tasks (23 dropped, shown in grey). Run time: 14 tasks, none judged yet. Build time: 96.
        Not placed: 75 with no stage and no capability, 6 with a capability only (T83 to T88). [numbers from data]
LEGEND: Passed · In progress · Needs you · Blocked or failed · Ready · Waiting · Done, not judged · Dropped

Stage / capability          | Tasks (squares)            | Judged          | Tier       | Gap
READ                        |                            | 0 of 1          |            |
  source-intake             | ▢                          | 0 of 1          | v2 must    | No live step (link: Engine)
UNDERSTAND
  item-classification       | ▢                          |                 | v2 must    |
  (in stage, no capability) | ...                        |                 |            | n tasks not filed to a capability
... all 7 run-time stages, every capability, even with 0 tasks ("no tasks yet")
Build time: Frame 1 · Define 19 · Teach 6 · Train 11 · Prove 19 · Ship 16 · Learn 24  (click to open the same table)
FOLD: Older consumer, reference only: tasks that served the first engine or Clef (count), by old phase
```
- Zero clicks: every run-time capability with its task squares, judged share, tier, gap; the unplaced counts in the header.
- One click: capability sheet (definition, goals, every task including no-goal and dropped); stage sheet.
- Data today: all of it. "Gap" links to Engine's gap for the same capability (one source, two views).

### 3.5 What would be lost, and questions
Lost: nothing; dropped tasks become visible (grey), unplaced tasks get a row.
1. Is this correct: Map shows task progress per capability, and Engine shows chain output per capability, with the same row order on both?
2. Is this correct: "Done, not judged" (149 to 151 tasks) gets its own colour, distinct from Waiting?
3. Is this correct: dropped tasks stay visible on Map as grey struck squares rather than hidden?

## 4. Work

Tasks are merged; phase chips are empty (no waves); cards carry no stage (plan section 1). B1 shows In progress forever (L2); T200 to T202 read failed though T201 records cut-over done (L7); 12 live tasks sit in run-time stages, all not judged (L14).

### 4.1 Inventory (`work` :446-469)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Subtitle | "n live tasks in m stages; k have no stage yet" | `sub.work` |
| E2 | Phase filter chips | "All" + one per wave (none today) | `D.waves` (0) |
| E3 | Board, 5 columns | Waiting, Ready, In progress, Needs you, Finished without passing, each with count | `grp()` over live tasks |
| E4 | Task card | id + title, capability tag, steps progress bar, who | task fields |
| E5 | Finished history (newest first) | header count, "n judged and passed, m no verdict", 10 rows, show all | `status` passed or completed, `last` |
| E6 | Task sheet (click) | crumb, pill, id, phase, why, steps, acceptance, needs, evidence, warnings, history | task |

### 4.2 Value
- E3, E4: What is being worked on, what waits on me, what is blocked? (Column "Finished without passing" mixes failed and blocked, S4.)
- E5: What finished recently, and was it judged?
- E1: How much work is unplaced?
- E2: no question today (no waves).
- E6: Why does this task exist and what proves it done?

### 4.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | MOVE into header line with run time / build time / no stage split | L14, plan P1 |
| E2 | REMOVE while `D.waves` is empty; return automatically when waves exist | plan section 1 |
| E3 | KEEP; column order Needs you, In progress, Ready, Waiting, Stopped; "Stopped" split into Failed and Blocked counts | S4 |
| E4 | KEEP; add stage chip; flag "no update for 48 h" (e.g. B1) on the card | L2, plan P1 |
| E5 | KEEP; add the judged pass rate here (moved from Rules): "judged: 12 passed, 13 failed" | L7, Rules E1 |
| E6 | KEEP | – |

### 4.4 Proposed front
```
HEADER: 191 live tasks: 14 run time, 96 build time, 81 no stage [all numbers from data; findings L14 said 12 run time on 209 tasks]. Needs you: 2. In progress: 4 (1 with no update for 48 h).
        Judged so far: 12 passed, 13 failed. Finished but not judged: 151 (no action for you).
BOARD   Needs you (2) | In progress (4) | Ready (0) | Waiting (3) | Stopped: failed 13 · blocked 8
        card: T224  title  [Stage: Connect] [capability]  steps ▓▓░  who
FINISHED, newest first (10, show all)
FOLD: Older consumer, reference only: tasks from the October phase plan and World Engine work (count)
```
- Zero clicks: what needs the owner, what is moving, what is stuck, with stage on every card.
- One click: task sheet.
- Data today: all of it. Note for the owner (not fixed by the viewer): T200 to T202 failed verdicts and B1 stuck in progress are ledger facts (L2, L7); the board shows them as recorded.

### 4.5 What would be lost, and questions
Lost: the empty phase filter (nothing in it). Justified.
1. Is this correct: the judged pass rate (12 passed, 13 failed) belongs on Work, not Rules?
2. Is this correct: "Finished without passing" is split into Failed and Blocked, since blocked tasks (for example T42, T148) are not finished?
3. Is this correct: a task in progress with no ledger write for 48 hours (B1 today) is flagged on its card?

## 5. Training

Today: a banner, then one fold holding the whole older training record. Rows are the older heads (Q12) with no stage column; the live chain's `ner_fewnerd`, `topic_landing`, `domain_rollup`, `claims_v1`, `decider`, `facts`, `independent_counter`, `identity_g4` and `windows` have no Training row; four rows are for steps not attached on window 105. KPI "0 of 11" cannot rise and uses 11 models against 15 audit rows (Q11). Static text says Area has no trained model while the chain runs `area_function` (Q13).

### 5.1 Inventory (`trainingView` :497, `trainingView0` :502-585)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Banner | "Models for the seven stages are not grouped here yet ..." | literal :499 |
| E2 | Fold "Older consumer training record" | holds E3-E17 | – |
| E3 | KPI "n of 11 models with every step shown" | 0 today | `TR.audit.rows`, `TR.models.length` (Q11) |
| E4 | KPI "steps shown" | ok cells of all cells | `TR.audit` |
| E5 | KPI "jobs running now" | count | `TR.live` (0) |
| E6 | Trust-check grid | 15 models x 14 method columns (Data ... v1), symbols, last changed, click for evidence; v1 count line; gaps line | `TR.audit` |
| E7 | "Live now" table | job, state, what, updated | `TR.live` |
| E8 | "What's next, in order" table | 30 steps: #, step, state, why, needs | `TR.next_flow` |
| E9 | Training curves, newest first | recent 24 h and earlier; families: answer-when-sure (1), encoder (4), condition per kind (3), area (1) | `TR.learning_curves`, `runs`, `kinds_runs`, `area_runs` |
| E10 | "Answer when sure" section | explanation with "Step 1 tolerance" and Jev/Clef teacher; table of 26 heads | `TR.selective` |
| E11 | Versus human labels line | CheckThat sentences, coverage, accuracies | `TR.selective_vs_human` |
| E12 | Recent result files table | 40 files, last 4 days | `TR.recent_results` |
| E13 | Teacher scores table | 6 heads against public truth (2026-11-12) | `TR.teacher_scores` |
| E14 | CPU students table | 14 rows on the engine's 1,736 stories | `TR.students` |
| E15 | Reference panels | What works, What doesn't, Evidence per cell, Every model (11), How to read | `TR.audit`, `TR.models`, `TR.note` |
| E16 | Entity extractors panel | Few-NERD sample, exact and overlap F1 per system | `TR.entity_bakeoff` |
| E17 | Baseline line in encoder curves | old sparse heads sealed scores | `TR.baseline_sparse_sealed` |

### 5.2 Value
- E6: For each model, which proof steps exist (data, curve, beats old head, outside truth ...)? Real question, but asked of the older head list.
- E8: What training work is next? (Older plan.)
- E9: Is a training run going well, and is one running now?
- E10, E11, E13: How much reading can a CPU model take off the teacher, and is the teacher right against public truth? (Older consumer question.)
- E12: What results arrived recently?
- E14: How well do students copy the older engine? (Older consumer.)
- E16: Which entity extractor is best on public truth? This is the live step `ner_fewnerd` (Extract).
- **No question**: E3 (cannot rise, Q11), E5 and E7 (duplicate Live; `TR.live` is empty), E1 (a note about absence).

### 5.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | REMOVE (replaced by the header line) | – |
| E2 | KEEP as the tab's history fold, renamed "Older consumer, reference only: first engine training record (11 models, 15 audit rows, 30 next steps)" | plan P2 |
| E3 | REMOVE (cannot rise; wrong denominator) | Q11 |
| E4 | FOLD | – |
| E5, E7 | REMOVE from Training; MERGE into Live (Live already shows all jobs) | duplicate |
| E6 | FOLD as is; on the front, its columns reused for the live model steps where a row maps | Q12 |
| E8, E10, E11, E13, E14, E15, E17 | FOLD | older consumer (Clef, Jev, "Step 1 tolerance", 1,736 engine stories) |
| E9 | MOVE the curves whose model is a live step to that step's row (sheet); others FOLD | Q12 |
| E12 | KEEP, front, one line: "n result files in the last 4 days" with click to list | – |
| E16 | MOVE to the front as the Training record of `ner_fewnerd` (Extract) | Q12 |

### 5.4 Proposed front: "The trained models inside the live chain, by stage"
```
HEADER: Window 105 runs 11 model steps (kind = model in /ops). k of 11 have a training record on this tab;
        0 of 11 have a correctness reading against outside truth on live items. Result files, last 4 days: 40.

Stage / step        | Answers on window 105     | Training record                  | Measured against     | Gap
UNDERSTAND
  windows           | 78 of 78                  | none                             | –                    | No training row (Q12)
  topic_landing     | 38 of 78 (40 abstain)     | draft match: "Domain (topic, 49)" | agreement / older teacher | Older label set, 49 to 17 map (C12)
  condition         | 70 of 78                  | draft match: "Condition (present)" + per kind curves | ... | Card text says not called (Q14)
  place_student     | 50 of 78                  | draft match: "Place (region, 8)" |                      |
  area_function     | 78 of 78                  | draft match: "Area"              |                      | Static text says no model (Q13)
  domain_rollup     | 78 of 78                  | none                             |                      | Legacy 49-to-17 map, unpromised (C12, C13)
  function_sentence, time, factuality_story | not attached on 78 of 78 | rows exist (older) | | Trained but not attached
EXTRACT
  ner_fewnerd       | 78 of 78                  | Entity bake-off: exact F1, overlap F1 (Few-NERD sample) | outside-gold sample | Not measured on live items
KNOWLEDGE
  novelty           | not attached on 78 of 78  | row exists (older)               |                      |
Rows with no model step (Read, Connect, World state, Decision): one line each, "no trained model in this stage"
FOLD: Older consumer, reference only: first engine training record (E2 to E15, E17 as today)
```
- Zero clicks: every model step of the live chain, how often it answers, whether a training record exists, what it is measured against.
- One click on a step: the matched audit row (14 method columns), its curves, its result files.
- Data today: `/ops.stages` (kind, outcomes), `/training` (audit rows, curves, entity bake-off). Missing: the step-to-training-row map; the matches above are a designer's draft from names and must be confirmed (question 2). Where no match: "no training record". Correctness on live items: "not measured" for all 11.

### 5.5 What would be lost, and questions
Lost: the "0 of 11 models" KPI (cannot rise, wrong denominator, Q11) and the duplicate jobs table (shown on Live). Both justified. Everything else stays in the fold.
1. Is this correct: Training lists the model steps that run in the live chain, by stage, and the older head list moves whole into the fold?
2. Is this correct: the draft matches (topic_landing to "Domain (topic, 49)", condition to "Condition (present)", place_student to "Place (region, 8)", area_function to "Area") are right? (yes / no per line)
3. Is this correct: the entity bake-off is the training record of the live `ner_fewnerd` step?

## 6. Quality

Merged structure (49 gates by stage), but: the Quality "outside truth" count overclaims (Q3); "20/37 passing" mixes build and run time, 13 passes are 34 to 38 days old (Q4, Q5); Q36 is unsure in one place and a pass in others (Q6); "thin" has three meanings (Q7); some gate scripts exit 0 on fail (Q8); heat bars ignore unmeasured gates (Q9); the funnel mixes pass counts with item yields (Q10); the Q25 card shows its last field only (Q1) and prints undefined/NaN (Q2).

### 6.1 Inventory (`quality` :786-805, `gateSheet` :857)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | KPI "gates measured" | 37/49 | `D.gates[].last` |
| E2 | KPI "failing" | count | `last.pass` false |
| E3 | KPI "bars lowered" | 0, "the bar has held" | `D.ratchet.relaxations` |
| E4 | KPI "passing of measured" | 20/37, "n checked against outside truth" | `last.pass`, `truth_source` |
| E5 | Legend | Passing, thin, failing, not measured, striped provisional, outlined lowered | static |
| E6 | Stage gate map | 13 stage rows (Learn has no gates): going in squares, coming out squares, heat bar, ok/measured | `gates` by `stage`, `side` |
| E7 | Gate square (hover, click) | id, dimension, test, threshold, truth | gate |
| E8 | "Yield through the gates" funnel | one bar per gate with `n_in`: id + population, n_pass/n_in | `last.n_pass`, `last.n_in` |
| E9 | "Has the bar held?" card | relaxations or the ratchet rule | `D.ratchet` |
| E10 | Gate sheet | status pill, id, dimension, applies to, bar kind, truth, unsure tag, bar, basis, population, latest, runs, bar changes | gate |
| E11 | Rail badge | bars lowered (0, hidden) | `ratchet.relaxations` |

### 6.2 Value
- E6, E7, E10: Which stage passes its checks, against what? (Main question of the tab.)
- E1, E2, E4: How much is measured and passing? (Mixed build and run time, Q4.)
- E3, E9, E11: Did anyone lower a bar after seeing results? (Real; answer today "no".)
- E8: How many items survive each gate? Answers only for true item yields; for pass counts it answers nothing (Q10).
- E5: How to read the squares.

### 6.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1, E2, E4 | MERGE into the header line, split run time and build time; outside-truth passes counted per split | Q3, Q4 |
| E3, E9 | MERGE into header line ("no bar lowered"); card returns when a relaxation exists | – |
| E5 | KEEP, rewritten for the shared chip (solid = outside truth, outlined = structure, ? unsure, – not measured, age suffix) | Q3, Q5, Q7 |
| E6 | KEEP as the stage-row table; heat bar shows passed of all gates, not of measured | Q9 |
| E7 | KEEP as shared chip | Q6 |
| E8 | MOVE into the gate sheet, only for gates whose population is items; print "not recorded" for missing n_pass | Q2, Q10 |
| E10 | KEEP; for the Q25 and Q26 gates list every field reading in the line, not the last one; show "script exits 0 on fail" warning where known | Q1, Q8 |
| E11 | KEEP | – |

### 6.4 Proposed front
```
HEADER: Run time: 20 gates, 20 measured, 7 pass, 1 unsure (Q36), 12 fail; 0 passes against outside truth.
        Build time: 29 gates, 17 measured, 13 pass (13 of all 20 passes are 34 to 38 days old, Q5). No bar lowered.

Stage       | Going in (chips)   | Coming out (chips) | Passed of all gates | Gap
Read        | Q.. ✓  Q.. ✓       | Q.. ✗              | 2 of 3              | passes are structure checks only
Understand  |                    |                    | 1 of 3              | 1 gate has no truth source (PROVISIONAL)
Extract     |                    | Q34 ✓ (outlined)   | 1 of 3              | Q34 measures a Knowledge step (C7)
Connect     |                    |                    | 2 of 4 (Q36 ?)      |
Knowledge   |                    |                    | 1 of 2              |
World state |                    |                    | 0 of 2              |
Decision    |                    | Q41 ✗              | 1 of 3              | Q41 33% of answers carry a reason (C8)
Build time: Frame 2/2 · Define 1/4 · Teach 6/12 · Train 1/6 · Prove 3/4 · Ship 0/1 · Learn no gates (click to open)
LINE: Window used per gate: n of 20 run-time gates were measured on window 104, a global store or a fixture, none on 105 (C2).
FOLD: Older consumer, reference only: Q25 and Q26 field readings of the first engine (157 field lines)
```
- Zero clicks: per run-time stage, which checks pass, against what, how old, and the gap.
- One click on a chip: gate sheet (bar, basis, population, every reading, yield bar if items).
- Data today: all except (a) which window each gate was measured on (C2): not in gate data; show "window not recorded" until the measure lines carry it; (b) "unsure" as data (Q6): hard-coded for now, flagged in the sheet; (c) "script exits 0 on fail" (Q8): not in data; listed by hand in the gate sheet note with the finding id, or left out until data carries it.

### 6.5 What would be lost, and questions
Lost: the funnel as a front card. Justified: it mixed two kinds of number (Q10); item yields stay in each gate sheet.
1. Is this correct: the front counts run time and build time separately, and the headline is the run-time count?
2. Is this correct: only passes measured against `outside-gold` get a solid chip; structure, replay and agreement passes get an outlined chip?
3. Is this correct: Q25 and Q26 (older engine field readings) move to the history fold, since they measure the first engine's fields?

## 7. Rules

Ledger process rules, kit v1.0 (they check how tasks are written, not the pipeline). The KPI "ready to enforce 4" comes only from B1 to B3 (L1); pass rate 48% is task outcomes (L7); the rail badge counts rules; warnings from already strict rules still add to the KPI (L15); defects matrix is always empty (0 tasks carry severity).

### 7.1 Inventory (`rules` :587-603, `ruleSheet` :868)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Banner | "Ledger process rules, kit v1.0 ..." | literal :601 |
| E2 | KPI "pass rate" | 48%, "12 passed, 13 failed" | task tones and labels |
| E3 | KPI "warnings" | 87, "13 rules" | `D.warnings[].count` |
| E4 | KPI "rules strict" | enforced + day one (7 + 25) | `D.rules` |
| E5 | KPI "ready to enforce" | count, "after n tasks; no-steps and no-acceptance stay warnings" | `warnings.ready`, `KEEP_WARN` |
| E6 | Warnings by rule bars | 13 bars, ready ones in accent | `D.warnings` |
| E7 | Defects matrix | severity by reach; "No defects recorded" | tasks with `severity` (0) |
| E8 | "Promoted to strict" chips | 7 rule names | `D.rules.enforced` |
| E9 | Rule sheet | count, ready pill, what was wrong, fix, tasks | `D.warnings[]` |
| E10 | Rail badge | 13 | `D.warnings.length` |

### 7.2 Value
- E6, E9: Which writing rule is broken most, on which tasks, and how to fix it?
- E5: Which rule could become strict now? (Answers wrongly today: only B1 to B3, L1.)
- E4, E8: Which rules already block a bad ledger line?
- E2: Are tasks passing review? Not a rules question (belongs to Work).
- E7: Which defects are open, by severity and reach? No question today: no task has a severity.
- E10: Is there anything on this tab? (Counts rules, L15.)

### 7.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | MERGE into header line | – |
| E2 | MOVE to Work header | L7 |
| E3 | KEEP in header, split: warnings from strict rules (already blocked going forward) vs from warning-only rules | L15 |
| E4, E8 | MERGE into the rule table (a "state" column: strict from day one / promoted / warning by owner decision / warning) | – |
| E5 | KEEP as state "could become strict", excluding rules whose warnings come only from B-ids; until fixed in data, say "from B1 to B3 only" | L1 |
| E6 | KEEP as the rule table | – |
| E7 | REMOVE from front while 0 tasks carry severity; one header phrase "no defects recorded (0 tasks carry severity)"; matrix returns when any does | data: 0 severity tasks |
| E9 | KEEP | – |
| E10 | KEEP, count "rules that could become strict" | L15 |

### 7.4 Proposed front: "Is the ledger being written properly?"
Rules are not pipeline stages, so this tab has no stage rows; it uses the same table shape with rules as rows, and a closing line for stage coverage.
```
HEADER: 13 rules warned 87 times. 7 rules are strict (blocked from now on), 25 strict from day one.
        Could become strict: 0 that come from real tasks (4 come only from B1 to B3). No defects recorded.
Rule            | What it checks (plain)          | Warnings (live / from strict rules) | State                        | Fix
no-steps        | a task lists its steps          | 18                                  | warning by owner (D63)       | ...
not-owner       | ...                             | 13 (strict now)                     | promoted                     |
... 13 rows, most warnings first
LINE: 81 tasks with no stage are checked here like any other; the rules do not look at stages.
FOLD: Older consumer, reference only: none (rules are kit v1.0 process; say so)
```
- Zero clicks: every rule, what it checks, how often, its state, the fix.
- One click: rule sheet with tasks.
- Data today: all; "what it checks (plain)" comes from `warnings[].text` (first sentence).

### 7.5 What would be lost, and questions
Lost: the empty defects matrix (0 rows of data) and the pass-rate KPI (moved to Work). Justified.
1. Is this correct: a rule whose only warnings come from B1 to B3 is not "ready to become strict"?
2. Is this correct: the pass rate (12 of 25) moves to Work?
3. Is this correct: the defects matrix stays hidden until at least one task carries a severity?

## 8. World news

The only tab fed by live windows (plan section 1). Problems: the step table has no stage column; the health chip ignores not-attached and deferred steps (L8); window 103 is missing (L9); windows sort by string (L10); percentile method not stated (L11); two p50 answers exist for the same chain (C10: 458 on 104 under Q33, 262.89 on 105).

### 8.1 Inventory (`opsView` :473-494)
| # | Element | What it shows | Data field |
|---|---|---|---|
| E1 | Health chip | health progress text | `/ops.health.progress` |
| E2 | Window chips | newest window, items traced, minutes, p50 (budget), p90 (budget), over budget n of N, stage errors | `/ops.window` |
| E3 | Step table "What each stage did" | 24 rows: step, kind, gate letter, outcomes, p50 ms | `/ops.stages` |
| E4 | "By version" table | 2 versions: windows, items, median p50, p90, story type answered, topic answered | `/ops.by_version` |
| E5 | "Every window run" table | 11 windows: version, date, items, p50, p90, over budget, story type, topic, unplaced, errors | `/ops.history` |
| E6 | Built footnote | build time and source folder | `/ops.built` |

### 8.2 Value
- E2: How fast and how clean was the latest window? (E2's "stage errors 0" hides 4 not-attached and 3 deferred steps, L8.)
- E3: What did each step do with the items? (No stage, so it does not answer "what did each stage do", despite its title.)
- E4: Is the new chain version better on speed and answer share?
- E5: How have windows gone over time? (Sorted wrongly, L10; window 103 missing, L9.)
- E1: Is the machinery idle? (Duplicate of the shell health line H4.)
- E6: How fresh is this page's data?

### 8.3 Disposition
| Element | Disposition | Evidence |
|---|---|---|
| E1 | REMOVE (duplicate of H4) | – |
| E2 | MERGE into header line; add not-attached and deferred counts; state "nearest-rank" percentiles | L8, L11 |
| E3 | KEEP, regrouped under the seven stages (shared stage-row table), steps as chips with hover (outcomes, median ms, gate letter); Read and World state rows show "no step" | C15, plan P3 |
| E4 | KEEP, moved under the windows table as one line per version | – |
| E5 | KEEP; sort by window number; list window 103 as "ran, no run record"; front shows last 5 windows of 100+ items, rest in a click | L9, L10 |
| E6 | KEEP | – |

### 8.4 Proposed front: "What the chain did with the latest news"
```
HEADER: Window 105, 2026-12-07, chain live-trace-v4: 78 items (small window, under 100), 45 min.
        Median 263 ms (budget 300), slowest tenth 882 ms (budget 600, nearest-rank), 16 items over budget.
        17 of 24 steps ran, 4 not attached, 3 deferred, 0 errors. Topic answered 68%, story type 88%.

Stage       | Steps (chip = name + items it ran on; hover: outcomes, median ms)  | Ran          | Gap
Read        | –                                                                   | 0 steps      | No chain step (C5)
Understand  | windows 78 · area_function 78 · domain_rollup 78 · topic_landing 38 ·  | 6 of 10      | 4 not attached: function_sentence, time,
            | condition 70 · place_student 50 · function_sentence – · time – ·      |              | factuality_story (and novelty in Knowledge)
            | factuality_story –                                                   |              |
Extract     | scan_dates · facts · independent_counter · tags_bundles · span_rules ·| 7 of 8       | claims_v1 deferred on 78 of 78
            | place_linker · ner_fewnerd · claims_v1 (deferred)                     |              |
Connect     | identity_g4 (deferred) · contradictions (deferred) · journal_durable · | 2 of 4       | 2 deferred
            | capability_list                                                        |              |
Knowledge   | structure_pack · novelty –                                            | 1 of 2       | novelty not attached
World state | –                                                                     | 0 steps      | No chain step
Decision    | decider                                                               | 1 of 1       | 33% of answers carry a reason (C8)
LINE: Stage of each step is a draft map (opkp.py); 7 steps doubtful (C6). Medians per step are true medians.
WINDOWS (100+ items, newest 5, by number): window | version | date | items | p50 | p90 | over | topic | story type | errors
        By version: v4 ... · v3 ...                       [click: all 11 windows, small ones marked, 103 "no run record"]
FOLD: none needed (no older-consumer content on this tab)
```
- Zero clicks: the latest window, stage by stage, with what ran and what did not.
- One click: a step chip opens its outcome counts and median; the windows line opens the full list.
- Data today: all of it (`/ops`). Not today: window 103 row (no run.json; show from folder name only, L9); stage of each step is the draft `STEP_STAGE` map (C6). Note the two p50 answers (C10): this tab shows the window record (262.89); Quality's Q33 chip shows its own reading (458 on 104) with its window named in the hover.

### 8.5 What would be lost, and questions
Lost: the separate health chip (same text is in the shell health line). Justified.
1. Is this correct: World news groups the 24 steps under the seven stages using the draft map, with "draft map" said on the page?
2. Is this correct: windows are listed by window number, and only windows of 100 or more items appear on the front?
3. Is this correct: "0 errors" is never shown alone, always with the not-attached and deferred counts?

## 9. Build order and risks

### 9.1 Order (owner priority Engine, Live, then the rest; each step undoable by `git checkout viewer.html`)
1. **Shared parts first** (one change, no tab looks different yet): pull `stageRows`, the chip, the gap text and the history fold out of `story()` into helpers; one shared glossary; chip outline rule by `truth_source`; age suffix; H4 retry pairing; H5 merged into H4 when empty. Story must render the same after this step (check: screenshot before and after, 1300 px and 390 px).
2. **Engine**: fold the old card whole (E2 to E25), then the capability table from `/ops` and `/data.journey`, with the draft step-to-capability map marked "draft". Needs one decision before build: draft map in the viewer, or `files:` served by the replay (cp.mjs change).
3. **Live**: services line, Stage column, retry chip, retry pairing. Data all present.
4. **World news**: stage-grouped steps (reuses the Engine helper and `STEP_STAGE`), header line, window sort and 103 row.
5. **Quality**: header split run/build, chip rule, funnel into gate sheet, Q25/Q26 to fold, Q2 "not recorded".
6. **Map**: run-time table, unplaced row, dropped squares, new colours, capSheet lists every task.
7. **Work**: header, column order and split, stage chip, 48-hour flag, pass rate moved in.
8. **Training**: live model-step table from `/ops` + draft row matches (after owner answers question 5.5-2), fold the rest.
9. **Rules**: rule table with state column, header, defects line.
After each tab: screenshot at 1300 and 390 px, a blind check of the numbers on the page against `/data`, `/ops`, `/training` (pass line set before the check), and a ledger line.

### 9.2 Risks
- **Draft maps carry the design.** Step to stage (`STEP_STAGE`, 7 doubtful steps, C6), step to capability (none served), step to training row (designer's draft). If they are wrong, Engine, World news and Training are wrong in the same way. Mitigation: a "draft map" chip on every row that uses one; owner questions above.
- **Small headline window.** Window 105 has 78 items (under the 100-item line the page itself uses). Headlines must say "small window" or use the last window of 100+ items.
- **Hard-coded facts.** Q36 unsure set (:782), banner dates (:765), `KEEP_WARN` (:586), rule list in Story (:417). Each is a place where page and data can drift; the brief keeps them visible but marked until data carries them.
- **Counts drift between reads** (209 tasks in the findings, 214 today). No number may be typed into the page.
- **Data-route changes.** Serving capability `files`/`measured`/`truth_source`, or gate measure windows, touches cp.mjs replay; a new server route would need a restart of :18766 (owner only). The design works without them by showing "not served" or "not measured".
- **Ledger facts look like page bugs.** B1 stuck (L2), T200 to T202 failed (L7), opkp.py task T202 (L13), gate scripts exiting 0 (Q8): the page shows them as recorded; fixing them is ledger or code work, outside this redesign.
- **Article text.** World news and Engine stay counts only; window 105 keeps article text on disk (C14), and no element may read `a/N.json` or `queue_rows.sqlite`.
- **Overlap between tabs.** Story (stage summary), Engine (capability output), Map (capability work), World news (window operations), Quality (stage checks) share the same row skeleton. Each header line must say its own question so they do not read as repeats.
