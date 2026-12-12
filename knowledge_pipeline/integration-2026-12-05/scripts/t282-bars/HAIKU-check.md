# HAIKU-check: T282 acceptance line (independent recomputation)

Checker: current session [H?] (Haiku 5.5; effort level unknown, inherited, not set in ~/.claude/settings.json). Read-only. No ledger write, no commit, no services, no hosted calls. Sealed id files (seal-a.ids, seal-b.ids) not opened.

Acceptance line: FAIL if any of the 7 readers (first 7 rows of t181-judges/judges.tsv) lacks both (a) a measure, item count, same-judge baseline and bar in the ledger before its run, and (b) a written reason that it has no judge.

**Verdict: FAIL.** Row 2 (pulse kind heads, 6 kinds) has a bar for job_security only. The other five kinds (air_pollution, biodiversity_loss, civil_unrest, cyber_insecurity, disruption) have neither a bar nor a written no-judge reason in the ledger note at L4422. judges.tsv says "no judge named" for them, but that is not the ledger. If a row counts as one reader, row 2 passes on its job_security bar, so the verdict depends on that reading.

## Per reader (note at L4422 vs recomputed from raw labels)

| Row | Reader | Gives in note | Note (a) | Recomputed (a) | Equal? |
|---|---|---|---|---|---|
| 1 | condition dial head | (b) reason: SENTiVENT labels finance-text change direction only; dial never measured | none | none | n/a |
| 2 | pulse kind heads (6) | (a) job_security only; other 5 kinds "never measured" (no reason) | n 6883, baseline 0.9707 (no Employment event), se 0.0020, bar 0.9747 | n 6883, no-event 6681, event 202, p 0.9707, se 0.0020, bar 0.9747 | equal |
| 3 | biodiversity_loss direction | (b) reason: no outside set | none | none | n/a |
| 4 | condition presence head | (b) reason: MAVEN-FACT labels factuality, licence unknown | none | none | n/a |
| 5 | story type head | (a) half only: CheckThat subjectivity (happened vs opinion); announced and forecast never measured | n 2076, baseline 0.6411 (OBJ), se 0.0105, bar 0.6622 | n 2076 (OBJ 1331, SUBJ 745), p 0.6411, se 0.0105, bar 0.6622 | equal |
| 6 | topic head | (a) MN-DS dev ids, n 1084, society | n 1084, baseline 0.1614, se 0.0112, bar 0.1838 | 1109 rows in train.jsonl for 1084 ids; deduped by data_id: n 1084, society 175, p 0.1614, se 0.0112, bar 0.1838 | equal (first-row dedup) |
| 7 | trait heads (51) | (b) reason: no judge named | none | none | n/a |

Row-level result: rows 1, 3, 4, 7 have (b); rows 5, 6 have (a); row 2 has (a) for one kind of six.

Notes on the numbers:
- SENTiVENT: the measure is the event_type field equal to "Employment" on each annotation, pooled over train, validation and test of sentivent_unified_sentence. The note says this measure was inferred from builder code; the raw field supports it.
- MN-DS: 23 ids appear more than once in train.jsonl, and 8 of those carry conflicting category_level_1 labels. The note's figures match first-row dedup. Sensitivity to the 8 conflicts was not tested.
- Story type: the note's "half only" coverage is a gap in the reader, not a missing bar. Announced and forecast have no judge and no reason written for them.

## Timing and scoring

- L4420 prediction 16:49:07Z, L4421 start 16:49:08Z, bars.json mtime 16:50:27Z, L4422 note 16:51:09Z (UTC). Steps and done lines (L4423 to L4425) come after the note. No run of these readers on the T282 judge sets appears between L4420 and L4422.
- Earlier history is not clean: about 300 ledger lines before L4421 mention MN-DS, CheckThat or SENTiVENT, including topic and story-type scores on dev slices from 2026-10-30 onward (for example L17 to L69, task T14). I did not establish whether those slices overlap the T274 dev.ids. So "before any run on these judge sets" holds for this card only.
- No reader was scored by this card, as far as the note says. The SCORED line in the note scores the card's own prediction, not a reader. I did not inspect the content of the L4423 to L4425 step lines.

## Could not verify

- Sealed slices were not opened, as instructed.
- I did not read bars.json or build_bars.py; the figures above come from the raw label files only.
- Sensitivity of the topic bar to the 8 conflicting duplicate ids.
- Whether the SENTiVENT Employment-event measure is the right construct for the job_security head (the note itself flags it as inferred).
- Licence terms for MN-DS, CheckThat and SENTiVENT beyond what judges.tsv lists.
- Overlap between earlier dev slices (T14 and later) and the T274 dev.ids.
