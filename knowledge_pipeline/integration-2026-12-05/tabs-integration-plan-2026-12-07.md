# Tabs integration plan (2026-12-07)

Owner ask (ledger L3716): go back through Story, Engine, Live, Map, Work, Training, Quality and Rules; find out whether everything is merged into the new seven-stage pipeline, uses the right words, is aligned; understand how it was converted; and show how the built pipeline reads live world news. Source: three read-only audits (Sonnet, counts and code only, no article text). Nothing was changed by the audits. Line numbers are in `knowledge_pipeline/.ledger/viewer.html` unless stated.

## 1. Are we merged? One line per tab

| Tab | Merged to v2.0? | What is old |
|---|---|---|
| Map | Yes (structure: stage, domain, capability from journey.yaml) | Hides 84 stage-less and 101 capability-less tasks without saying so; bare "tier" and "confirmed" words |
| Quality | Yes (49 gates, 13 stage rows shown: Learn has no gates; 37 measured, 21 passing) | Never shows `truth_source`, so a structural pass looks like an outside-truth pass; run-time and build gates not divided |
| Story | Partly (stage cards merged) | "Pulse" wording, "Clef" in the truth strip (347), hard-coded model names ('Sonnet x2 . Haiku x2' at 347; 349 prints C.name and C.version from the card), roadmap P0 to P12 from phases.json dated 2026-10-30 |
| Work | Tasks yes | Phase chips empty ('No phases yet.' at 379; subtitle template at 860 renders 'in 0 phases'; 408 is a task filter); no stage on cards |
| Rules | No, by design: ledger process rules, kit v1.0 | Not labelled as process rules; "ready to enforce" invites enforcing no-steps and no-acceptance, which owner decisions D63/D64 keep as warnings |
| Live | Neutral job monitor | Phase column from phases.json (14 entries: P0 to P12 less P5, plus P7b and W; dated 2026-10-30), not stages |
| Engine | No | Card is ledger L2350 (2026-11-12): layers 'Macro / Pulse', 'Area', 'Understanding'; 12 Clef mentions |
| Training | No | Same old rows; Domain meaning topic, Area, Capability, "Step 1 tolerance", Clef answer rows, 328-question text |
| World news (new) | Yes, the only tab fed by the live windows | Starter: no stage or gate columns yet |

## 2. Terminology: which word wins (contract v2.0)
- Stage = one of the 7 run-time stages; "build stage" for Frame to Learn. Say run time vs build time.
- Gate = a Q-gate only. The G0 to G6 processing steps are called "step" (line 447).
- Head = per-field small model; student = the exported file. Drop "expert", "reader" in labels.
- Domain and capability as defined in journey.yaml. "Area" is old frame (training-card label only). "Domain" meaning topic is renamed "topic".
- Claim = product word; "assertion" only as the contract capability name. Evidence: say "ledger evidence" or "claim evidence".
- Item = the unit read (gates, contract); "story" only for news text. Window = a batch of items (rename ledger `window_hours`). Trace = per-item chain folder; run = a job.
- Phase = ledger work batch (wave/ceremony retire). Provisional and abstain stay as written. Clef, World Engine = "older consumer, reference only".

## 3. How it was converted (cited)
Before 2026-12-05 the plan carried engine-tolerance gates; 5 of 21 tasks were judged against Clef (foundation-map section 3). 2026-12-05 owner reset the goal (L3344, L3345 D70), called legacy pulls a miss (L3349 D71) and "don't go backwards" (L3360 D72). Draft contract carrying the old frame was held back (L3372, BREAKING CHANGE B1 L3390); a new draft kept 27 of 27 v1.0 gate ids, added `truth_source` to all 49 gates (L3378, L3379, L3413). Owner: it should match the pipeline (L3391). Owner yes to cut over 2026-12-06 (L3459); cut over with no enforce and no refile (L3475); back-out tag `pre-contract-v2-2026-12-06`. Since then gate scripts T203 to T215 gave readings (most miss or pass thin) and one live window (T217).
Not converted: 84 stage-less and about 105 build-stage tasks not refiled; `rules/ledger.yaml` still kit v1.0; `amendments.json` stale; `journey.yaml:1` still says DRAFT; `toolchain.yaml` has about 211 Clef or old-frame mentions; Engine and Training content; A7 to A13 not applied.

## 4. Plan, in order
**P1 Words and honesty on the existing tabs (small, undoable by git checkout of viewer.html; owner-approved kind of edit).** Work: stage chips plus an "unplaced" chip, subtitle "N tasks in M stages". Story, Map, Work: split run time (7) from build time (7). Map and Story: "N tasks have no stage or capability and are not shown". Story: "Pulse" to "Progress", "Clef" to "teacher", no hard-coded model names, hide the P0 to P12 roadmap until it covers 14 stages. Quality: `truth_source` chip on gate sheet and a marked square for non-outside-truth passes. Rules: retitle "Ledger process rules (kit v1.0)", footnote stage-less tasks, suppress "ready" for no-steps and no-acceptance. Replace "gate" for G0 to G6 with "step".
**P2 Engine and Training catch up.** Re-record the engine card with `cp.mjs engine` using the 7 run-time stages as layers and the v2.0 gate readings; group Training models by stage; fold Clef, Jev and 328-question rows into one collapsed "older consumer (reference only)" panel; Live Phase column from each task's stage, plus window and version columns for window jobs.
**P3 Live world news.** One-time mapping of chain step name to stage (opkp.py MAP already holds a draft; verify against chain.jsonl). Then: World news gets the seven-stage strip and 5 to 10 anonymous item rows of stage state codes (no title, text or URL); Story gets a "latest window" card per run-time stage; Map gets per-capability counts; Work links T-window tasks to their counts. Counts and structure only.
**P4 Contract tidy (owner yes needed).** `amendments.json` record A1 to A6 as already in v2.0; journey.yaml header; A7, A9, A11, A13 only with the evidence at L3704 (A12 no change; A3, A5, A6, A8, A10 unsure); a real glossary file from section 2; refile the 84 stage-less tasks.
**P5 Prove the migration.** One item through all seven stages with its answer traced to source bytes (T215: 0 of 98 now, decider does not record pointers; live-pipeline change, owner only), then the live decider run, then unpark T153 to T155 (owner holds them until this works).

## 5. Open for the owner
Start P1 and P2 and P3 (viewer label and data work, no live code)? Restart the ledger viewer on :18766 (needed for World news data route)? P4 contract edits? P5 decider change and live decider run?
Not checked by the audits: rendered pages, whether :18766 serves the newest viewer.html, toolchain.yaml row by row, chain step names against stage names.

## 6. Blind check of this plan (2026-12-07, L3718 bar)
Two blind Haiku checkers: 53 of 68 claims confirmed (78 percent), 6 wrong (corrected above), 9 unsure (toolchain.yaml 211 count not reproduced: 166 Clef lines plus 60 other; amendments.json staleness; exact phrase 'Step 1 tolerance' not found, 'tolerance' and 'noise band' found separately; L3378 is a prediction; G0 to G6 labels not in viewer.html; World news 'only tab fed by live windows' not verified). Pass line 90 percent: MISSED, prediction 85 to 95 wrong. Local MM3-0001 to 0009 in /workspace/_remove/tabs-mm3: C1 stage names fails on every tab because names arrive as data (so judged on code path); Map and Quality ALIGNED, Training OLD, Story Engine Live Work Rules World-news PARTLY; MM3 missed Clef and tolerance text that grep finds in Story, Engine and Training.
