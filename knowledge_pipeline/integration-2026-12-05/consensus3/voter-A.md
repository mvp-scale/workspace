# Voter A [S2], lens: GOAL (CPU reader, engine errors inside tolerance)

## BLOCKER
Row 3 / S-0003 asks for human raters (2 + adjudicator, alpha >= 0.667 per key used); the owner rules raters out, and B3 found 0 of 16 keys with exact open-licence truth.
So nothing on record can say whether Clef or a reader is RIGHT; it can only say whether a reader changes engine outputs relative to Clef (the frame of F-0020 and D-0004).

## OPTION a: public-proxy anchor
- Measured: Clef and student scored on open public datasets, per key, Wilson intervals. Truth: dataset labels for a neighbouring construct (MN-DS topic, SENTiVENT event).
- Keys: 6 marked proxy (health_risk up/down, job_security up/down, prices up, social_division up); blind reader accepts only 3 (N-0056). 10 keys get nothing.
- S-0003 bar: CANNOT be met (no direction on most proxies, no rater pair per key, so no alpha; wrong text domain). Closable: none of 4, 5, 9, 10, 11.
- Cost: CPU. Blast: small. Licence terms partly unconfirmed (MN-DS article text); scoring only. Already allowed as labelled proxy (L3227).

## OPTION b: written exception, "substitution" track beside an unmet step 3
- Measured: replace Clef answers with the reader's, replay the engine, worst of 180 output ratios against tolerance (d) (pass <= 1, existing D-0004). Per key TPR/FPR vs Clef with Wilson intervals as diagnosis.
- Truth: none. Reference = Clef (rule named before the run), on stories frozen and unused in training/selection. Every figure reads "substitution for Clef, not accuracy".
- Keys: all 16 reported; the student covers 8, others keep Clef; keys with 0-7 positives (S3M) are reported "not estimable".
- S-0003 bar: CANNOT be met. S-0003 stays open, unproven, quoted unchanged; C-0009/C-0010 (which rule is right) stay open.
- Closable, only under the owner's exception and only as new step records with bars written before a new run: 9 (shared/smoothed threshold, max TPR-FPR), 10 (n needed for the step-1 target, not AP 0.8), 11 (paired bootstrap, Wilcoxon, Holm, >=3 real seeds; "reference set" replaced), 5 offline part (corrected counts through tolerance (d)). 4 NOT closable: its question (student miss or Clef wrong) needs truth. Engine switch stays the owner's. 12 not covered.
- No past result closes anything: R-0242 fails even against Clef (8.36; 10.14 raw). The exception buys no pass.
- Limit: F-0020 point target FPR .0025 needs about 1,533 negatives per key for a zero-error Wilson upper bound under it; TPR .95 needs >=73 positives all caught. On 880, per-key point certification is impossible; the end-to-end replay is the judge.
- Cost: CPU for replay and fits. A fresh frozen set may need Clef labels (local GPU, owner's yes); first check which stored rows are unused. No hosted, no money. Blast: ledger records and offline files; undo by superseding note.

## OPTION c: LLM jury as raters
- Measured: alpha among several model families, adjudicated labels as reference. Truth: model agreement.
- Keys: up to 16 where positives exist. S-0003 bar: a number >= 0.667 might appear, but it is NOT the bar (humans); correlated raters (row 2), and breaks "system agreement is not accuracy".
- Closable: none honestly. Cost: GPU or hosted money; hosted Jev with article text is a gate. Blast: high (false reference spreads to 4, 5, 9-11).

## PICK: b (with a as a labelled side report, never a bar)
Why for the goal: the goal is to take Clef's place without moving outputs past tolerance; the Step 1 target and tolerance are already defined against Clef, so this is the question the engine can be judged on without raters. It does not make the reader or Clef correct; if Clef is wrong, the reader copies it.
Not a team decision: it replaces a method requirement and releases order (L3228 left that to the owner; D61 releases later steps as agreement only, "closing no step"). The team may only recommend it.
Owner would have to allow, in words, one D-line:
1. Step 3 recorded "not met: no human raters"; it stays open and its bar unchanged.
2. Steps 5 (offline), 9, 10, 11 may proceed AND close as "substitution against Clef, not accuracy" on pre-written bars; 4 stays unmet.
3. Which Clef rule is the reference (recommend the engine rule, since the engine runs it; majority-of-3 reported beside it).
4. Separately, if needed: local GPU for fresh Clef labels (chunks under 1 h). Engine switch not included.
Without that line: keep status quo (agreement runs, closing nothing) plus option a.
First runs after a yes: file step bars and predictions; build the frozen set; replay the best reader once.

## DATA (opened)
- cat /workspace/CLAUDE.md; .claude/skills/decide/SKILL.md; docs/research/2026-10-18 Fable method.md (rows 1-11, sections 3.1-3.3, 4.1-4.3; grep + sed).
- node tools/ledger.mjs show S-0003 | C-0011 (R-0231..R-0244) | N-0056 | F-0020 | D-0006 | D-0004. (D-0060/61/66 are not World Engine ids.)
- knowledge_pipeline/.ledger/ledger.jsonl: D60, D61, D62-D66, L3226-L3240 (grep/python).
- integration-2026-12-05/{fable-alignment.md, b3-truthmap/truth_map_v2.tsv, s3-manifest/notes.md}; grep s3-manifest/counts.json.
- probes/world-engine/sensitivity.py (grep lines 8-33, 83-223); wc -l data/newsreader/labels/clef-q4km*.jsonl (1736, 880 w3, 752 ext).
- Arithmetic: z^2(1-.0025)/.0025 = 1532.7; z^2(.95)/.05 = 73.0.
- Not done: no replay run, no MM3, did not check which rows are unused in training; did not read other voter files.

## WRONG IF
- The owner's goal is a reader that is correct (not one equivalent to Clef): then b answers the wrong question and step 3 simply stays blocked.
- An open-licence, human-labelled set with the keys' direction constructs and multi-annotator labels turns up (then alpha is computable there; use it).
- On the frozen set, exact Clef answers shuffled between its own wordings do not sit at ratio about <= 1 against tolerance (d) (the yardstick does not transfer).
- sensitivity.py's injection reference is not Clef labels (check: sensitivity.py inject_joint/replay input).
- A frozen unused set of useful size cannot be built from stored or approved labels: then 11 and 10 cannot close under b either.
