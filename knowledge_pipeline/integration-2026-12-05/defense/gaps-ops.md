# Gaps: World news (ops) front, consolidation check

Checked: def.txt and new.js in /workspace/_remove/defense/ops. MM3 run MM3-0001 (tools/mm3local class, quick, 9 yes/no + 2 decisions), gate fail. All 9 yes/no answers match my own reading (see the MM3 section).

## (a) Why the page exists now
Job decided 2026-12-08 (ledger L3848, three of three voters): "World news: what did the chain do with the latest window". Brief: integration-2026-12-05/tabs-redesign-brief-2026-12-08.md, section 8.

## (b) Decisions a reader can make from the front
- Latest window (tile 1): is the window fast and clean? Items, minutes, median and slowest-tenth against budget, stage errors, items over budget.
- Steps that ran (tile 2): how many of the steps ran, and which stages have steps that ran.
- Steps that did not run (tile 3): how many did not run, grouped by reason (not attached, deferred).
- Hook (folded summary): which stages have no step; opening it shows the step table.
- Footer: build time and source folder.

## (c) Element status (E1 to E6 from def.txt section 8.1)
| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 Health chip | MISSING (pointer only) | new.js:47 `'Machinery health is on Live. Pass or fail per gate is on Quality.'`. Brief: REMOVE, duplicate of H4 | No, if Live shows H4 (not checked here) |
| E2 Window chips | FRONT | tile 1: `Window ${wn}: ${W.traced} items in ... minutes`, `${W.errors} stage errors.`, `Median ${r2(W.p50)} ms against a ...` | No |
| E3 Step table | FOLD | `summary: 'Invite: ...'` wraps `stepTbl`; columns Stage, Step, Outcomes (items), Median ms. Kind and gate letter absent: MM3-0001 Q1 0.07, Q2 0.15 | No by the value test (Outcomes answers "what did each step do"). Owner rule "lose nothing" breached for kind and gate letter |
| E4 By version | FOLD | second table in `Windows and versions` fold, with Median p50/p90, story type and topic answered | No |
| E5 Every window run | FOLD | `Windows and versions: all N windows run` fold; table sorted by `wnum`. No "unplaced" column (grep: 0 hits; MM3-0001 Q4 0.14). Window 103 not handled (MM3-0001 Q5 0.13) | No by the value test. Unplaced lost under "lose nothing" |
| E6 Built footnote | FRONT | `class: 'muted', text: 'Built ... Z from the window records under demo/mockups/structure-live.'` | No |

Value questions (def.txt 8.2), same mapping: E2 "how fast and how clean" = FRONT. E3 "what did each step do" = FOLD. E4 "is the new version better" = FOLD. E5 "how have windows gone over time" = FOLD. E1 "is the machinery idle" = MISSING here, pointer to Live. E6 "how fresh" = FRONT.

Totals: FRONT 2 (E2, E6). FOLD 3 (E3, E4, E5). MISSING 1 (E1, pointer to Live).

## (d) Subtitle consistency: NO
Shell subtitle, still under the title: "The run-time side of the pipeline: windows run, counts, latency, what is running. Not the training engine."
Page job: "World news: what did the chain do with the latest window".
The subtitle describes all windows and "what is running"; the job is the latest window, and "what is running" now points to Live. The page's own sub line says "This page answers: what did the chain do with the latest window of news?", so the two texts on one page disagree.

## (e) REAL GAPS
1. Window table lost the "unplaced" column (E5). Window header list has no unplaced; grep 0 hits; MM3-0001 Q4 0.14. Breaches "lose nothing". Not a value-statement loss.
2. Step table lost kind and gate letter (E3). Header is Stage, Step, Outcomes, Median ms; brief wanted gate letter in a hover. MM3-0001 Q1 0.07, Q2 0.15. Breaches "lose nothing". Not a value-statement loss.
3. Window 103 is not handled (brief L9: "ran, no run record"). new.js only maps OPS.history and nothing adds 103; MM3-0001 Q5 0.13. Impact depends on whether OPS.history holds 103 (not checked).
4. Subtitle contradicts the page job (section d).

Deviations from the brief (not losses of content):
- Front shows no windows; brief said the last 5 windows of 100+ items on the front, rest in a click. All windows are in a fold instead.
- Percentile method: "nearest-rank" not stated (grep 0 hits; brief L11). Only "Median means the middle item; slowest tenth means the 90th-percentile item".
- Step chips with hover became a table.
- Hook and tile 2 wording: "has no step that runs" is computed from `steps.some(STEP_STAGE === id)`, which checks whether a step is assigned to the stage, not whether it ran. A stage whose steps all did not run is not flagged, but the text says it has no step that runs.
- Not verified: the `olderFold` definition (not in new.js) and whether it uses name="more" (one-open-at-a-time).

## MM3 run MM3-0001 (tools/mm3local class req-gaps.yaml, quick)
Answers (score shown as MM3 gives it; I read it as its yes-score, not verified):
- Q1 gate letter rendered: no, 0.07. My reading: no.
- Q2 kind rendered: no, 0.15. My reading: no.
- Q3 median ms rendered: yes, 0.94. My reading: yes.
- Q4 unplaced count rendered: no, 0.14. My reading: no.
- Q5 window 103 listed as ran with no run record: no, 0.13. My reading: no.
- Q6 windows sorted by number: yes, 0.94. My reading: yes.
- Q7 health chip progress text: no, 0.08. My reading: no.
- Q8 not-attached and deferred counts: yes, 0.90. My reading: yes (reasons tile).
- Q9 build time and source folder: yes, 0.67. My reading: yes.
- Decision 10 (severity): medium, p 0.43, unsure. Decision 11 (route): fix, p 0.68.
Split: none per question. Gate fail is from the expected-yes items that are missing (Q1, Q2, Q4, Q5, Q7).
Request notes: dry-run warned that Q8 and Q9 each join two questions; I ran it once and did not split them. The decisions section was added only because the schema requires it (decisions are not yes/no and do not count toward the nine).
