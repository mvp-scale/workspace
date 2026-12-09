# Crew 4: LOST items T268 to T273 (41 = 18+9+7+5+1+1). Recommendations only.
Source list: /workspace/demo/mockups/viewer-redesign/v4/gap-check-final.md lines 9-60. Live text: /workspace/knowledge_pipeline/.ledger/viewer.html (old text still in code, shown only inside the "Older <tab> record" folds per GO.md status 2026-12-08). Check command used: grep -cF "<text>" viewer.html and grep -rlF over v4/*.html.

## T268 Engine glossary terms (18)
- Group A, RESTORE (11 items: "Low end of 95% range minus target", "Alpha under 0.667", "Share of items with no majority (Snorkel conflict)", "Partly stated... 75 to 90%", "Needs judgment... under 75%", "Items nobody scores... until owner says adopt", the Snorkel and Cleanlab/consensus-library definitions, "Model, Annotate, Model, Annotate", "Glossary: hover any dotted term", "Two models agree this often" is T269).
  Reason: these define numbers still shown on the new Engine/Work pages (0.667 threshold appears in work.html, sealed set 1,499 appears in v4/engine.html but not its rule). Brief section 0 and E23 already decided one shared glossary (MOVE); none exists. GO.md lists "glossary built but only inside Engine's old record" as a known gap. Text-only, small blast radius, no live code.
  Evidence: grep -c Snorkel viewer.html = 2, v4/*.html = 0; grep -c Krippendorff viewer.html = 6, v4 = 1 (one file); gap-check-final.md lines 12-21,31; GO.md "Known gaps".
- Group B, RETIRE (7 items: Document classification, Event detection, Event-type classification, Ordinal classification, and their four one-line recipes, "Recipe in industry"/"Building now" headings are T269).
  Reason: ontology-trainer task-type recipe cards belong to the older consumer (World Engine frame, CLAUDE.md "No legacy frame"); no gate or stage page uses them. Keep inside the old-record fold.
  Evidence: grep -c 'Event-type classification' viewer.html = 1, v4 = 0; CLAUDE.md "No legacy frame".
- Contested/needs owner: whether the glossary lives on Engine front or a shared helper (GO.md T231 helpers). Fold into existing task T231/T232 area rather than a new build.

## T269 Engine old-record fold keeps names only (9)
Items: Later phase; Same voter twice; same model twice gives same answer; Sonnet vs Haiku; Two different models agree (ceiling); how often labellers agree; Recipe in industry; Building now; "no GPU, no API · loads in s".
Recommendation: RESTORE as full text inside the fold (not on the front). Reason: Brief 1.3 promised the fold "kept whole ... exactly as rendered today"; v4/engine.html fold has names only, so the promise is unmet. The viewer.html fold already carries the text (Sonnet vs Haiku = 2 hits in viewer.html, 0 in v4), so the live viewer satisfies it; the gap is in the v4 mock-up only. Cheapest: no live change, update the mock-up note, or retire the 9 as mock-up-only if the live fold is accepted. "Ceiling" definition (two models agree = student ceiling) is the one worth also putting in the glossary (T268 A).
Evidence: gap-check-final.md lines 11,14-17,29-31; grep -c 'Older engine record' viewer.html = 0, v4 = 1 (live fold titled "Older Engine record" style differs; verify wording before closing).

## T270 Quality legend and column labels (7)
- RESTORE: "Going in", "Coming out" (stage gate map column headers). Brief E6 (tabs-redesign-brief-2026-12-08.md:414) and 6.4 :425 say KEEP; built page drops them with no recorded decision. Evidence: grep 'Going in' viewer.html = 1, v4/quality.html = 0.
- RESTORE: "applies to" (gate sheet label). Brief E10 :398 lists it KEEP; v4 gate sheet lacks it. Evidence: viewer.html:861.
- RETIRE (fold into one legend line): "Passing, thin margin", "Striped: provisional bar", "Outlined: bar was lowered", "bars lowered". Reason: Brief E5 :413 rewrites the legend to "solid = outside truth, outlined ..."; the new page has no lowered-bar marker, so the old marker text has nothing to label. But provisional output must be visibly marked (CLAUDE.md "weak quality is not a blocker"): recommend keeping ONE legend sentence for PROVISIONAL and thin-margin, restore only that. Contested: owner call whether a "bar was lowered" marker should exist at all (CLAUDE.md "never move a bar after results" argues it should be visible if it ever happens).
  Evidence: grep -F 'Striped' viewer.html = 1, v4 = 0; viewer.html:792-793,798,858.

## T271 Loading, empty and error states (5)
- RETIRE (as separate items): "Loading operations data." / "No operations data. The /ops route did not answer." (World news), "Loading training data." (Training), "No finished runs match." and "+ more, see All runs" (Live).
- But RESTORE the behaviour for the error and empty states, not the wording: a page with no error state shows blank on failure, which hides a failed /ops. The live viewer.html still has all five (viewer.html:309,336,475,476,504), so nothing is lost today; the risk is only if the v4 designs replace the code. Recommendation: keep the existing code strings when v4 is ported; mock-ups are static and need no state text. Low priority, fold into the port task (T236/T233 follow-up).
  Evidence: grep -cF 'did not answer' viewer.html = 3, v4 = 0; 'see All runs' viewer.html = 1.

## T272 Live says "v6b-student is the challenger" (1)
Recommendation: RETIRE the sentence from the Live front; do not copy it forward. Reason: gap-check says v4/training.html states the opposite (new engine, not the student, is the live reader) and the sentence is a v1-era world claim. The live viewer.html:408 still prints it, so it is a stale statement that contradicts a newer page: contested, owner/main session should confirm which is true against /data (grep of /data finds v6b-student only in Training history text, not as a live "challenger" field).
Evidence: viewer.html:408; v4/training.html mentions v6b only as historical RESULT text; gap-check-final.md line 36.

## T273 North star button on Rules (1)
Recommendation: RETIRE from Rules, keep on Story only. Reason: viewer.html:1526 shows the button only when view === 'story' (D.northStar.statement); it was never on rules()/quality(), so the "loss" is a mislabelled item. The north star lives in contract v2.0 north-star.yaml, which Story already surfaces. Cost of restoring on Rules is low if the owner wants it; no gate depends on it.
Evidence: viewer.html:1479,1526; /workspace/knowledge_pipeline/.ledger/contract/v2.0/north-star.yaml exists.

## Needs the owner / contested
T268 group A placement; T270 lowered-bar marker; T272 which statement is true.
