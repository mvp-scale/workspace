# Captain groups: what is left (2026-12-11, ledger L4210)

Source: the page data at :18766/data (261 tasks). Not re-derived from ledger.jsonl.
Page counts: completed 179, dropped 33, blocked 17, failed 13, passed 12, in progress 4, waiting 3. Ready 0, needs you 0.

## Nothing is left for a captain to do today
- B1, T256, T272: every step is closed. They wait for the owner's yes to close them under the holder name "agent".
- T230: four studies, Opus plan and voters are closed. Only step 4 (owner decision) is open.
- Everything else is blocked or waiting on the owner.

## Groups, ready for a captain once the owner answers
Captain rule (feedback_captain_pattern): use only for 3-4+ independent paths, one reading pass, crew of 3+ with a success bar, crew recommends and the main session writes the ledger.

| Group | Tasks | Owner step first | Then the captain does | One reading pass | Paths |
|---|---|---|---|---|---|
| A Close-out | T256, T272, B1, T230 | yes on the holder name; yes or no on the T230 merge plan | nothing; the main session closes them | none | 0 (no captain) |
| B Four rules | no-severity, no-blast, no-area, bug-no-evidence | "enforce <rule>" per rule | wire each rule into the ledger tool and test it on a copy | cp.mjs rules section | 4 (captain fits; needs owner yes for engine change) |
| C Gap decisions | T252, T253, T257, T258, T262, T265, T267 | unpark them | one decision record each (build, fold or drop), no code | contract v2.0 coverage, then crew-1..4.md | 7 (captain fits) |
| D Lost viewer items | T268, T269, T270, T271 | unpark them | restore or retire each item in the viewer | viewer.html Quality, Live and Engine sections | 4 (captain fits) |
| E Domain chain | T152, then T153, T154, T155 | lift the D70/D72 hold; T153-T155 need spend | run in order, not parallel | playbook 00 section 9 | 1 chain (no captain) |
| F Owner asks | T176, T179, T181, amendments A7-A13 | the owner's answers | record them | GO.md | 0 (no captain) |

Not work: T42, T148 (older consumer, reference only); 13 failed Conv I0-I11b (contract v2.0 conversion, closed as executed, not as passed).

## Correction
The Haiku scout file (`frontrun-groups.md` in the scratchpad) missed T265 and T267, called T153-T155 blocked (the page says waiting), and said B1 and T272 can start (they are finished). This file replaces it.
