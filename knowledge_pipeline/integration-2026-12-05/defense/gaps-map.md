# Map page: gap check, 2026-12-08

Inputs: `/workspace/_remove/defense/map/def.txt`, `/workspace/_remove/defense/map/new.js`. Also read (read-only): `knowledge_pipeline/.ledger/viewer.html` :529 (`mapOld`), :546 (`MCATS`). MM3 run: MM3-0001.

**(a) Why the page exists:** owner job decided 2026-12-08 (ledger L3848, three of three voters): "Map: where does each task sit by stage and capability". It comes from the tabs-redesign brief, section 3 (inventory E1-E7 and dispositions), as quoted in def.txt.

**(b) Decisions a reader can make from the front:** tiles new.js:9-13 (tasks filed to a capability; capabilities explored; conquered; tasks passed; done, not judged); hook new.js:33 (unplaced-task counts, opens to the list at :34); stage summaries new.js:25 (which stage to open); colour key new.js:35.

**(c) Element table** (FRONT = visible without opening a fold; FOLD = inside a `details` fold; MISSING = nothing in new.js)

| # | Original element | Status | Evidence | Real loss? |
|---|---|---|---|---|
| 1 | E1 subtitle counts (no stage + no capability; capability only) | FRONT | new.js:33 `Invite: ${noneNone.length} live tasks sit on no stage and no capability, and ${capOnly.length} have a capability but no stage` | No |
| 2 | E1 stage-only count | FOLD | new.js:34 `Live tasks with a stage but no capability: ${stageOnly.length}` | No |
| 3 | E2 legend (incl. Done, not judged; Dropped) | FRONT | new.js:35 `secLbl('Colours ...'), legend`; entries from viewer.html:546 MCATS | No |
| 4 | E3 stage header, passed/total | FRONT | new.js:25 `${lv.length} live tasks, ${c.good} passed` | No |
| 5 | E3 stage goal; colour bar | FOLD | new.js:17 `h('p', { class: 'mt', text: s.goal })`; bar only in old record (viewer.html:535 `seg(sc)`) | No |
| 6 | E4 domain heading | FOLD | new.js:18 `h('div', {..., text: d.name})` inside stageFold | No (no value statement) |
| 7 | E5 capability row: name, squares, passed/total | FOLD | new.js:21-22 `msq(cts)`, `${p} of ${clv.length} live tasks passed` | No |
| 8 | E5 heat bar | FOLD (old record only) | viewer.html:537 `heatbar`, reached via new.js:39 `olderFold` | No |
| 9 | E5 tier chip with meaning on hover | MISSING | new.js:22 `Tier: ${cp.tier || 'not set'}`, no hover. MM3-0001 Q9: no | No (tier is not in the value question) |
| 10 | E6 definition, confirmed, tasks with no goal | FOLD | new.js:22 `h('p', {text: cp.definition})`; new.js:23 `Tasks filed to this capability with no goal` | No |
| 11 | E6 goals with acceptance and their tasks | MISSING from new.js (sheet only) | new.js:21 `onclick: () => open('cap', cp.id)`; sheet code not in file. MM3-0001 Q5: no | No (sheet still opened by new.js:21) |
| 12 | E6 dropped tasks listed by ID | MISSING | new.js:22 shows count only (`${dr} dropped`); new.js:30 lists dropped only with no stage. MM3-0001 Q6: no | No (dropped tasks do not serve the capability); disposition unmet |
| 13 | E7 stage question and goal | FOLD | new.js:17 `s.question`, `s.goal` | No |
| 14 | E7 per-capability bar | FOLD (old record only) | viewer.html:537 `heatbar`, via new.js:39 | No |

Count: FRONT 3, FOLD 8, MISSING 3 (of 14 elements). No separate stage sheet: no `open('stage'` in new.js (grep, exit 1); its content now lives in the stage fold.

Value questions (def.txt 3.2): V1 stage progress, FRONT new.js:25. V2 which capability has work and is passing, FOLD new.js:21-22 (front tile new.js:10 gives a count only). V3 what a capability or stage promises and which tasks serve it, FOLD new.js:17, 22-24, plus sheet :21. V4 tasks not on the map, FRONT new.js:33. V5 colour reading, FRONT new.js:14, :35; "Confirmed" still has no definition on the page (already true before the redesign). No value question has lost its answer.

**(d) Subtitle consistency: NO.**
- Old shell subtitle (def.txt, still shown under the title): "Stage, domain, capability. Each square is a task. Not in any row: N with no stage and no capability, M with a stage only."
- Decided job: "where does each task sit by stage and capability". The old text names the axes but states the old split and a "not in any row" count, not the job.
- The page's own sub, new.js:31: "This page answers: where has the work explored the pipeline ... and where has it been conquered?" That is a different question from the decided job.

**(e) REAL GAPS**
- G1. The page declares the wrong job. new.js:31 asks "explored / conquered", while def.txt records the job as "where does each task sit by stage and capability". Owner rule: one job per page.
- G2. Two subtitles, neither matches the decided job: the shell subtitle (def.txt top) and new.js:31. The shell subtitle keeps the old "M with a stage only" split that the brief flagged (S3).
- G3. The hook mixes two bases. new.js:6 sets `noneNone` from `liveT` (dropped excluded) and `capOnly` from `T0` (dropped included), and new.js:33 reports both in one sentence. Dropped tasks with a capability and no stage are counted in one term only. Shown from code; I did not count the data.

Disposition gaps, not losses (row 9, 12, and build stages): G4 tier meaning on hover not built (MM3-0001 Q9 no). G5 dropped IDs under a sub-heading not built (row 12). G6 build stages are full folds (new.js:37) rather than one line under run time (def.txt 3.3, E3).

**MM3 run MM3-0001** (`tools/mm3local class req-gaps.yaml`, quick, reads def.txt + new.js only; gate fail, consensus SPLIT, escalate true). Probability read as P(yes): inferred from the pattern, the output does not label it.
- Q1 subtitle count on front: 0.48 (unsure). Mine: yes (new.js:33). SPLIT.
- Q2 legend on front: 0.85 yes. Agrees.
- Q3 stage header passed/total on front: 0.17 no. Mine: yes (new.js:25). SPLIT.
- Q4 heat bar: 0.04 no. Agrees (row 8, fold only).
- Q5 goals with acceptance: 0.02 no. Agrees.
- Q6 dropped by ID: 0.10 no. Agrees.
- Q7 domain heading on front: 0.06 no. Agrees (fold).
- Q8 stage question and goal on front: 0.75 yes. Mine: fold only. SPLIT on the word "front" (it is rendered, inside a fold).
- Q9 tier with hover meaning: 0.17 no. Agrees.
Decisions: severity top "high" 0.36; route "ship" 0.41 (unsure). Not used as evidence. Q1 and Q8 are compound, flagged by the dry-run; a split would be firmer. Drill (`mm3 template drill --parent MM3-0001`) not run; not asked.
