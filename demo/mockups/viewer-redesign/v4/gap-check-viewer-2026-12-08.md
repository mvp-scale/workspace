# Gap check on the REAL viewer (2026-12-08, after T231 to T236, commit 1ef02b2)

Method (run in Chrome on http://localhost:18766): for each rewired tab, call the OLD render function (kept unchanged, e.g. `engineOld()`), take every leaf text unit of at least 8 characters (digits normalised, case folded, duplicates removed), and test that it is present in the text of that tab's "Older <tab> record (reference only)" fold on the new page. Misses would be listed.

| Tab | Old text units | Found in the older fold | Missing |
|---|---|---|---|
| Engine | 318 | 318 | 0 |
| Live | 58 | 58 | 0 |
| World news | 49 | 49 | 0 |
| Quality | 39 | 39 | 0 |
| Map | 57 | 57 | 0 |
| Work | 45 | 45 | 0 |
| Training | 528 | 528 | 0 |
| Rules | 24 | 24 | 0 |
| **All** | **1,118** | **1,118** | **0** |

What this proves: every piece of text the old tabs showed (with today's live data) is still reachable on the new tab, inside its closed older-record fold. What it does not prove: (1) it is true by construction because the fold calls the old function, so it shows the folds work and are filled, not that the new front says the same things; the 41 LOST items from the earlier mock check (gap-check-final.md) are therefore kept, but only inside the folds; (2) Story's old text (`storyOld`, 22 strings) is not in any fold and is not covered here; (3) shared shell strings (health line, alarm strip) are unchanged and not tested; (4) the v6b-student "challenger" versus "live" contradiction is still open.
Before: the mock-only check found 148 of 341 strings missing from the new pages, 41 LOST.
