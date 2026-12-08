# Quality front page: gap check (2026-12-08)

Sources read: `_remove/defense/quality/def.txt`, `new.js`, and the helpers in `knowledge_pipeline/.ledger/viewer.html` (read-only). The brief file named in def.txt was not opened; its dispositions are quoted from def.txt.

**(a) Why the page exists:** job "Quality: which stages pass their gates and against what truth", decided 2026-12-08 (ledger L3848, 3 of 3 voters), per def.txt section 6 of the tabs redesign brief.

**(b) Decisions a reader can make from the front** (new.js lines 8-12, 14-15, 16, 19):
- Is the bar met overall: "X of M" gates passing, of those measured (tile 1).
- Where work is missing: gates never read (tile 2) and "never read" per stage (summary rows).
- Outside-truth health: "X of Y" passing (tile 3), and the hook that lists the misses.
- Run-time health: run-time gates passing (tile 4).
- Whether any bar was lowered: "N bars lowered" (tile 1 subline).
- Which stage passes and which has unread gates: stage rows (line 15).

**(c) Original elements** (FRONT = rendered in new.js; FOLD = only in a fold or click-through sheet; MISSING = nowhere)

| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 gates measured 37/49 | FRONT | new.js:9 `of ${M.length}`; :10 `Out of ${G.length} gates` | no |
| E2 failing | FOLD | Not in new.js. Old KPI `kpi(F,'failing')` viewer.html:1187; per-gate "miss" pill new.js:29 | no (M minus P is derivable; not in its value question) |
| E3 bars lowered | FRONT | new.js:9 `R.length bar(s) lowered` | no |
| E4 passing of measured; n outside truth | FRONT | new.js:9 `P of M` (all gates); :11 `oP of oR` | no; headline still mixes build and run (REAL GAP 1) |
| E5 legend | FOLD | Old legend viewer.html:1186; new.js:21 has only the "provisional" line | no strict loss; thin-margin key gone from front (fidelity 5) |
| E6 stage map | FRONT rows; squares and heat bar FOLD | Rows new.js:14-15; squares/heatbar viewer.html:1191-1194 only | no |
| E7 gate square hover | FOLD | Table new.js:26-29 has Gate, Checks, Bar, Truth; no dimension column | no (dimension in sheet tags) |
| E8 yield funnel | FOLD | Old funnel viewer.html:1196-1197 (in olderFold); per-gate "n/N kept" only in gate sheet | no (per-gate answer exists in sheet) |
| E9 "has the bar held" card | FRONT count; card FOLD | new.js:9 subline; card viewer.html:1199-1205; "Bar changes" in sheet | no |
| E10 gate sheet | FOLD (click-through) | `gateBtn` new.js:28 opens the sheet; `gateSheet` viewer.html ~1290-1299 has all fields | no |
| E11 rail badge | outside page | viewer.html:1341, shown only when relaxations > 0 | not a page element |

Totals: FRONT 5 (E1, E3, E4, E6, E9), FOLD 5 (E2, E5, E7, E8, E10), MISSING 0. E11 excluded (rail).

Value questions in def.txt: "Which stage passes, against what?" FRONT rows plus FOLD table and sheet (answered). "How much is measured and passing?" FRONT tiles 1-2 (answered). "Did anyone lower a bar?" FRONT subline, answer 0 (answered). "How many items survive each gate?" FOLD only, per gate in the sheet; no front view across gates. "How to read the squares?" FOLD legend; squares no longer on front.

**(d) Subtitle consistency: NO.** Old shell subtitle (def.txt): "Quality going in and coming out of each stage. A hollow square is not measured yet." New page sub-line (new.js:17): "which contract checks have been read, which pass, and which were never measured." The old subtitle describes in/out squares and a hollow glyph the front no longer draws (gateSq is only in the old fold, viewer.html:1191-1194), and it omits "against what truth", which the job names. The page shows two conflicting descriptions.

**(e) REAL GAPS** (strict count of element answers lost: 0. These are gaps against the brief's own dispositions.)
1. Headline mixes build and run gates. Tile 1 is `P of M` over all gates (new.js:9). Brief Q4 and the E4 disposition say split run time and build time. Only a run-time tile was added (new.js:12); no build-only count.
2. Stale passes are not visible on the front. No age appears in new.js. Brief Q5 says 13 passes are 34-38 days old, and the E5 disposition wants an age suffix. Age appears only in the gate sheet (`ago(g.last.ts)`).
3. Subtitle is wrong for the new page (see d).
4. The "reference only" fold on the same page still shows the defects: heat bar divides by measured gates only (viewer.html:1194, `pctOf(ok2, m.length)`, Q9 unfixed), and the old mixed KPI (viewer.html:1187, Q4).

Disposition or fidelity gaps (not element losses):
5. Thin-margin passes show as plain "pass". `gverdict` (viewer.html:1210) has no thin branch and `gpass` (1209) counts them. The gate sheet keeps "Passing, thin margin". Brief Q7.
6. "Script exits 0 on fail" warning (Q8, E10 disposition): no match in viewer.html (grep).
7. Gate sheet prints nothing when n_pass is missing; E8 asked for "not recorded" (sheet line for Latest only prints when n_in is set).
8. Ratchet card is not conditional (E9 said it returns when a relaxation exists). Front has the count only; the card is always in the old fold.

**(f) MM3 check: run MM3-0001** (`tools/mm3local class req-gaps.yaml`, quick, local Clef, no hosted call; gate fail on counts, legend-visuals and drilldown; consensus SPLIT, escalate true; $5.00 budget left).
MM3 returned per-probe scores, not answer text. I read each score as the probability the answer is yes. That reading is my assumption.

| # | Question (new.js) | MM3 score | Read as | My reading | Agree? |
|---|---|---|---|---|---|
| 1 | failing count on front | 0.15 | no | no | yes |
| 2 | gates measured of all | 0.73 | yes | yes | yes |
| 3 | run-time passing separate | 0.95 | yes | yes | yes |
| 4 | thin-margin legend | 0.13 | no | no | yes |
| 5 | heat bar per stage | 0.02 | no | no | yes |
| 6 | squares sorted by side | 0.50 | unsure | no | SPLIT |
| 7 | dimension in gate table | 0.58 | lean yes | no (table cols line 26) | SPLIT |
| 8 | per-gate funnel | 0.03 | no | no | yes |
| 9 | list of relaxations | 0.16 | no | no | yes |

Decisions: severity "medium" (p 0.42); route "fix" (p 0.42). My reading: fix. Also, the dry-run counted 12 questions; I numbered 11 (9 probes and 2 decisions). Not resolved.
