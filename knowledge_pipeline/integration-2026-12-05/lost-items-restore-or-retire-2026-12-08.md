# T239 Lost items: restore or retire (2026-12-08)

Prediction and pass line: ledger L3994. Source: demo/mockups/viewer-redesign/v4/gap-verdicts-all.json (41 LOST). Old text lives in the closed "Older <tab> record" folds of the real viewer, so nothing is gone; the question is the new front. Read-only; no viewer or ledger edit.

## Summary
RESTORE 16, KEEP-IN-FOLD 25, RETIRE 0 of 41.

RETIRE rule: needs a verified owner line, contract or decision id naming the item. Verified and relevant but not specific enough to retire any single item: D70 L3345 (older consumer is reference only) and task B2 L3732 (old words leave the front except one reference panel); both support KEEP-IN-FOLD for the old-consumer terms, not removal. No item has a line that names it, so none is retired. Prediction (>=10 restore-or-keep, <15 retire) holds.

Top 8 RESTORE by reader value:
1. Row 31: World news error state: a failed /ops looks like "no news", the worst silent failure.
2. Row 37: Going in / Coming out columns: show what each stage takes and gives; the brief put them on the front and the build dropped them.
3. Row 33: Bars lowered count: the honest signal that a pass was made easier; recorded as converted but not visible.
4. Row 34: Thin-margin status: separates a safe pass from a barely pass.
5. Row 26: Shared glossary on the front: built as glossary(), shown only in Engine older record; every tab uses dotted terms.
6. Row 25: Chain load seconds: the real-time CPU claim has no number on the front.
7. Row 35: Provisional (striped) marker: tells a reader which bars are provisional.
8. Row 39: Gate sheet "applies to": says which stage or items a gate covers.
Also RESTORE (smaller): 1 Gap definition, 2 alpha 0.667 meaning, 21 sealed-set rule, 27 and 28 Live empty and overflow lines, 30 loading line, 36 lowered marker (needs a mark other than outline).

Owner flags: row 29 (v6b-student challenger) is contradicted by v4/training.html, not restored; row 40 (North star) is a Story-tab question.

## engine
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 1 | Later phase | Field-status word for fields marked later in engineOld verdict() (:976). older World-engine consumer card (engineOld, viewer.html fields/TERMS :435-:1064), reference only per D70 L3345 | KEEP-IN-FOLD | Describes the old consumer layer fields, not a seven-stage item; D70 (L3345) puts the old consumer at reference only; B2 (L3732) keeps it in the older-consumer panel. |
| 2 | Low end of the 95% range minus the target, in points. Negative means short. | TERMS entry for the Gap column (low end of 95% range minus target, points). | RESTORE | Engine front and every gate table that shows a Gap: hover on the Gap header via the shared glossary; v4/engine.html has no Gap definition. |
| 3 | Alpha under 0.667: labellers do not agree beyond chance. Fix the definition befo | TERMS entry for Krippendorff alpha under 0.667 (labellers do not agree beyond chance). | RESTORE | Work tab: hover on the 0.667 threshold the page already shows (work.html), via shared glossary. |
| 4 | Same voter twice | Label line in engineOld consensus card: same model labelling twice (self-agreement). Clef-era consensus fitness. | KEEP-IN-FOLD | Consensus fitness belongs to the older consumer; brief E23 says older-only terms stay in the fold. |
| 5 | The same model labelling the same item twice gives the same answer this often. | TERMS text for Same voter twice. | KEEP-IN-FOLD | As row 3. |
| 6 | Sonnet vs Haiku | Label line in engineOld: two model families agree (cross agreement). | KEEP-IN-FOLD | As row 3. |
| 7 | Two different models agree this often. Our ceiling: a student should not be expe | TERMS text for Sonnet vs Haiku, incl. the student-ceiling idea. | KEEP-IN-FOLD | Older consumer term (brief E23); the ceiling idea reappears as the per-gate baseline and ceiling on the new Quality bars. |
| 8 | Share of items with no majority. Industry calls this conflict (Snorkel). | TERMS text for conflict rate (Snorkel word). | KEEP-IN-FOLD | Older-only vendor term (brief E23). |
| 9 | Partly stated, partly judged. Models agree 75 to 90%. | TERMS text for the middle difficulty band in the old fitness verdict. | KEEP-IN-FOLD | Old fitness verdict bands are gone from the front (drop register: ready verdict converted to ANSWER/PROVISIONAL/ABSTAIN). |
| 10 | Needs judgment or subtext. Models agree under 75%. | TERMS text for the hardest difficulty band. | KEEP-IN-FOLD | As row 8. |
| 11 | Open-source tool that combines several noisy labelling sources into one label an | TERMS entry for Snorkel (tool description). | KEEP-IN-FOLD | Older-only vendor term (brief E23). |
| 12 | Library that builds one consensus label from several annotators and scores every | TERMS entry for the Krippendorff-style consensus library. | KEEP-IN-FOLD | Older-only vendor term (brief E23). |
| 13 | Model, Annotate, Model, Annotate: pilot-label a small set, refine the definition | TERMS entry for the Model-Annotate cycle (MAMA). | KEEP-IN-FOLD | Older recipe name, not used on seven-stage pages. |
| 14 | Document classification | Pattern name in engineOld recipe lines. | KEEP-IN-FOLD | Older-consumer pattern label. |
| 15 | Give a whole text one label from a fixed list. The oldest, best-supported recipe | TERMS text for the document-classification pattern. | KEEP-IN-FOLD | As row 13. |
| 16 | Event detection | Pattern name in engineOld. | KEEP-IN-FOLD | As row 13. |
| 17 | Decide whether a text reports an event of interest. Rare events make this lopsid | TERMS text for event detection. | KEEP-IN-FOLD | As row 13. |
| 18 | Event-type classification | Pattern name in engineOld. | KEEP-IN-FOLD | As row 13. |
| 19 | Given an event, say which type (ACE and TAC-KBP are the standard sets). | TERMS text for event-type classification. | KEEP-IN-FOLD | As row 13. |
| 20 | Ordinal classification | Pattern name in engineOld. | KEEP-IN-FOLD | As row 13. |
| 21 | Labels with an order (minor to extreme). Neighbouring steps are near-misses. | TERMS text for ordinal classification. | KEEP-IN-FOLD | As row 13. |
| 22 | Items nobody scores or labels until the owner says adopt. Stops us tuning to the | TERMS entry for sealed set: items nobody scores until the owner says adopt. | RESTORE | Engine front: hover on "sealed set (1,499 items)" which v4/engine.html already shows without the rule. |
| 23 | how often labellers agree on each answer | Sub-label of the Per answer column in the old consensus card (engineOld :1023). | KEEP-IN-FOLD | Older consumer consensus card. |
| 24 | Recipe in industry | Line "Recipe in industry" in engineOld (:1040). | KEEP-IN-FOLD | Older consumer field; brief E23. |
| 25 | Building now | Layer status chip in engineOld layer() (:1048). | KEEP-IN-FOLD | Older consumer layer status; the new front has its own stage status. |
| 26 | no GPU, no API · loads in   s | Chain-speed tile text on the old engine card (E9): no GPU, no API, loads in N s. | RESTORE | Engine front, speed tiles: load seconds of the seven-stage chain next to the window speed (the real-time CPU goal in CLAUDE.md); brief line 127 moves tiles into the fold only. |
| 27 | Glossary: hover any dotted term on the page | Hint line on the old Engine glossary fold. | RESTORE | Every tab: a one-line hint over tables with dotted terms, once the shared glossary() is shown on the front (Engine front, below the capability table). |

## live
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 28 | No finished runs match. | Empty state of the history filter (viewer.html:336). | RESTORE | Live tab history table: show when a chip filter matches nothing. |
| 29 | +  more, see All runs | Overflow line of the active table (viewer.html:309), shown past 6 rows. | RESTORE | Live tab active table: keep so a long list never silently cuts. |
| 30 | v6b-student is the challenger | Train box note in the old Story/Live strip (viewer.html:388): v6b-student is the challenger. | KEEP-IN-FOLD | v4/training.html says the new encoder does NOT clearly beat v6b-student, so the old line is stale or wrong; do not restore. Owner or data check needed. |

## world news
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 31 | Loading operations data. | Loading state of opsView (viewer.html:475). | RESTORE | World news tab: show while /ops loads (low value, transient). |
| 32 | No operations data. The /ops route did not answer. | Error state of opsView (viewer.html:476 and :664, :689). | RESTORE | World news tab: without it a failed /ops shows a blank page that looks like no news. |

## training
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 33 | Loading training data. | Loading state of trainingView0 (viewer.html:504). | KEEP-IN-FOLD | build_training.py makes a static page; the state cannot occur. |

## quality
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 34 | bars lowered | Quality tile text: how many bars were lowered (qualityOld :792). | RESTORE | Quality tab header line: "N bars lowered" (drop register line 15 says converted, but v4 tiles do not show it). |
| 35 | Passing, thin margin | Legend and status text: passing but within the thin margin (qualityOld :792, :858). | RESTORE | Quality tab Verdict column and legend: brief section 0 defines thin; v4 shows none. |
| 36 | Striped: provisional bar | Legend: striped bar = provisional bar (qualityOld :793). | RESTORE | Quality tab legend and stage rows: provisional marker (distinct from the truth-source value). |
| 37 | Outlined: bar was lowered | Legend: outlined bar = bar was lowered (:793). | RESTORE | Quality tab legend; note brief E5 reuses outlined for structure, so a different mark is needed for lowered. |
| 38 | Going in | Column header of the stage gate map (qualityOld :798): what goes into a stage. | RESTORE | Quality tab stage tables: Going in chips column (brief 6.4 proposed front :425). |
| 39 | Coming out | Column header (:798): what comes out of a stage. | RESTORE | Quality tab stage tables: Coming out chips column (brief 6.4). |
| 40 | applies to | Gate sheet label (:861): which stages or items a gate applies to. | RESTORE | Quality tab gate sheet: add the field (brief E10 KEEP). |

## rules
| # | old text (80) | what it was | verdict | where / reason |
|---|---|---|---|---|
| 41 | North star | Button and heading of starSheet() (:874, :911), shown only on the Story view. | KEEP-IN-FOLD | Belongs to the Story tab (storyOld keeps it), not Rules/Quality; no Story mock exists. Owner call whether Story front needs it. |
