# Main phase report [S2], 2026-12-05 (loop started by D59, L3195)
"Main phase" is a planner's definition (work-and-loop.md section 1), not the owner's. It does NOT reach the goal of the engine reading from a CPU reader.

| Check | State | File or line |
|---|---|---|
| M1 every round has a final or gated state | met | queue.yaml; next_item.py --summary |
| M2 copy-safe analysis run once | met: B1 L3201, B2 L3200 (miss), I5prep L3206 (miss), T181 L3205 (miss) | rest gated |
| M3 method step 3 truth map; 4-11 gated with one ask | met | b3-truthmap/; needs-you.md ask 3 |
| M4 truth map 16 rows, splits recorded | met: split 6 vs 3 | N-0056 |
| M5 no engine prediction waiting without a reason | met by note, not by score: 12 waiting, all with reasons (not independently checked) | N-0057 |
| M6 close packets | met: five; two wrong statements corrected | packets/; L3202, L3203 |
| M7 one batched ask, written once | met | needs-you.md |
| M8 handoff current | see GO.md top block | |
| M9 this report | met | |

## Predictions made in this loop
right: B1 (by its letter; mostly replays). partial: R-0233 truth map. wrong: B2 anchor filter, T181 judges, B8 packet citations, I5prep.

## Checks
Blind or independent Haiku: B1/B2, packets, truth map and judges. Local MM3-0896 on B2 only: counts and direction agree, one range question unsure, gate fail. MM3 calibration on file facts 27 of 27 (MM3-0893..0895): easy questions only. Not independently checked: I5prep, triage, the 12 unscorable reasons.

## Cost (helper tokens as reported)
Planning: 2 Opus planners + 1 Opus review, about 418k. Loop: 3 Sonnet builders about 366k, 3 Haiku checks about 188k; loop total about 554k against a proposed 600k a day. 0 hosted spend, no GPU jobs started by the loop, nothing committed.
