# Story: gaps from the old page to the new front (2026-12-08)

Shortcode: [H?] (letter Haiku from the system prompt; digit unknown, settings.json has no effortLevel key).
Sources: /workspace/_remove/defense/story/def.txt, new.js; viewer.html storyOld (line 391), runningStrip (308), draw() (1333); ledger T223 (L3806-L3808); north-star.yaml line 3.
MM3: MM3-0001 (tools/mm3local, verb class, depth quick, 12 questions, where def.txt + new.js). Consensus SPLIT, escalate true.

## (a) Why Story exists now
Story is the first tab. T223 rebuilt it because the old page was click-heavy, "Where we are" had no value and the roadmap was partly wrong (L3806). The new front is one screen of the seven run-time stages, facts first. Page job (L3848): which of the seven stages is live and what is its biggest gap.

## (b) Decisions a reader can make from the front
- Which stages have steps running, and how many of their steps (stageRow: "N of M steps running").
- Whether each stage's gates pass, with hover values (chip).
- How many tasks are judged per stage, and how many failed.
- The biggest gap per stage (Gap column).
- Up to 4 items needing the owner, and the next 3 tasks.
- Not decidable from the front: which stage is live (no marker), whether anything runs now, the overall pulse.

## (c) Original elements (from storyOld; def.txt does not list them)
| # | Original element | Disposition | Evidence | Real loss |
|---|---|---|---|---|
| E1 | Stage cards: name and question | FRONT | new.js stageRow: `h('b', { text: st.name })` + `st.question` | no |
| E2 | Stage pass count and need-you pill | FRONT partial: "X of Y tasks judged · N failed"; need-you pill dropped | storyOld: `sc.need ? h('span', ... need you)` | yes, small |
| E3 | "Now" tag on the current stage | MISSING | storyOld: `s.id === here ... 'Now'`; new.js has no currentStage; MM3-0001 item 2 = no (0.04) | yes |
| E4 | Running now strip | MISSING from Story (on Live tab) | storyOld: `runningStrip()`; new story() does not call it; viewer.html line 308 | yes, on this page |
| E5 | Next up card: first task's why and step count | FRONT partial: titles only (nextBody) | MM3-0001 item 5 = no (0.02) | yes, small |
| E6 | Needs you card: 5 items, "+N more" | FRONT partial: 4 items, no count; 4 rule types filtered out | storyOld: `need.length > 5 ? ... '+N more'`; new.js: `need.slice(0, 4)` and the filter; MM3-0001 item 6 = yes (0.92) for reason text | yes |
| E7 | Pulse card: ring, tasks passed, 14-day sparkline, "bars lowered" pill | MISSING | storyOld: pulseCard; new.js has no ring, sparkline or ratchet; MM3-0001 item 3 = no (0.02) | yes |
| E8 | Phases roadmap | FOLD (closed; retitled "Older plan from October 2026") | new.js: `details` with roadmap(); MM3-0001 item 7 = yes (0.77) | no |
| E9 | Older field method (truth strip) | FOLD (closed) | new.js: `truthStrip()` in details; MM3-0001 item 8 = yes (0.84) | no |
| E10 | Subtitle and North star link | Not in story(); set in draw(): `story: first(D.northStar.statement)` plus a North star button | viewer.html draw(); MM3-0001 item 9 = no (0.12), but the code is outside new.js | link no; subtitle see (d) |

Counts: 1 FRONT, 3 FRONT partial, 3 MISSING (E4 moved to Live), 2 FOLD, 1 shell. Total 10.
Note: storyOld's `phases` strip is defined but never returned, so it was not on the old page; not counted as a loss.

## (d) Subtitle finding
The subtitle is now the north-star sentence from .ledger/contract/v1.0/north-star.yaml line 3: "Turn any stream of short content into small, fast CPU models...". It does not fit the page job: it names no stage and says nothing about which stage is live or its gap.
def.txt says the original subtitle is "still in the viewer code". It is not: grep for "Read a stream of short content" in viewer.html returns nothing. The text is in contract-v2/build_draft.py and other drafts only. def.txt is wrong on this point.

## (e) REAL GAPS
- G1 Which stage is live has no marker. Only "N of M steps running" implies it (E3; MM3-0001 item 2 = no).
- G2 The subtitle is the north-star sentence, not the page job, and it names none of the seven stages (d).
- G3 Running now is gone from Story (E4). The owner rule "lose nothing" applies; Live still has it, so this is a move, not a deletion.
- G4 Pulse card dropped, with the "bars lowered" pill and the overall tasks-passed count (E7). The only visible trace is the Quality nav badge in draw().
- G5 Needs you hides 4 rule types with no count and no "+N more" link (E6). T223 asked for no Needs you noise, so the filter may be intended; the missing count is not.
- G6 Next up loses the first task's why sentence and step counts (E5).
- G7 Per-stage need-you count dropped (E2). Small.

## MM3 notes
- MM3-0001 gates: front-facts fail, running-next fail, roadmap-history fail; goal unsure (p 0.67). Severity (item 10) unsure: top "none" at p 0.24. I disagree: at least 3 original elements are missing.
- Item 9 split: MM3 says no because new.js lacks the subtitle; the page shows it through draw(). Item 11 (job answerable from new.js alone): MM3 yes (0.65); mine is partly, because the live stage is only implicit (G1).
- MM3 saw def.txt and new.js only; it could not see the old code, so old-element questions were judged on the new page alone.
