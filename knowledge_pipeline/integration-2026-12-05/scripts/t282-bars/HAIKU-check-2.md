# T282 blind check 2 (fresh independent checker, Haiku 5.5)

Session code: [H?] (Haiku 5.5; effort level not found in ~/.claude/settings.json, so unknown). Read-only, no ledger write, no commit, no services, no hosted calls. Read: judges.tsv (first 7 rows), the ledger T282 and related notes (L4419 to L4429), and the raw anchor files. Did not read HAIKU-check.md, bars.json or build_bars.py. Did not open seal-a.ids or seal-b.ids.

Acceptance line used: FAIL if any of the 7 readers lacks both (a) a measure, item count, same-judge baseline and bar (guess baseline + 2 x standard error) in the ledger before its run, and (b) a written reason that it has no judge. Strict reading applied: a reader that has a bar for part of its job must give a written reason for the rest, or it fails.

## Recomputed bars (from raw labels, equal to the T282 note unless stated)

| Measure | n | share p of top label | se = sqrt(p(1-p)/n) | bar = p + 2 se | Note |
|---|---|---|---|---|---|
| Topic (MN-DS dev.ids, first row per id) | 1084 | 0.1614 (society, 175) | 0.0112 | 0.1838 | EQUAL. 25 duplicate train rows; 9 ids have conflicting category labels across duplicate rows, not mentioned in the note. |
| Story type (CheckThat gold_T30, 2076 items) | 2076 | 0.6411 (OBJ, 1331) | 0.0105 | 0.6622 | EQUAL. |
| Pulse job_security (SENTiVENT sentence split, 6883 rows) | 6883 | 0.9707 (no Employment event, 6681) | 0.0020 | 0.9747 | EQUAL. Measure = event_type "Employment" present (202 rows); measure is the builder's reading, not checked against s04p_proxy.py. |

## Per reader (strict, whole reader)

1. Condition dial (SENTiVENT, change direction only): FAIL. A judge exists on disk for direction, but the ledger gives no n, baseline or bar for it. The written reason covers only the dial value ("dial value never measured"). Literal "lacks both" reading would be arguable; strict reading fails it.
2. Pulse kinds (6 kinds): PASS. job_security has a bar (row 3 above). The other five (air_pollution, biodiversity_loss, civil_unrest, cyber_insecurity, disruption) have a written no-judge reason at L4427 (judges.tsv gap column: no judge named).
3. Biodiversity direction: PASS. Written reason at L4422 ("no outside set"); judges.tsv shows no judge.
4. Condition presence: PASS, arguable. Written reason at L4422 (MAVEN-FACT labels factuality, licence unknown). MAVEN-FACT is on disk for a neighbouring target, so the reason is about mismatch, not absence of any file.
5. Story type: PASS, with a caveat. Bar for the CheckThat proxy (row 2 above). Announced and forecast: no-judge reason at L4427. judges.tsv also lists MAVEN-FACT for this head; the ledger neither bars nor excludes it.
6. Topic (MN-DS): PASS. Full bar (row 1 above). Label is the category text field, not an IPTC code; the 9 conflicting duplicate ids are not in the note.
7. Trait heads (51 linear heads): PASS via written reason at L4422 ("no judge named"); judges.tsv confirms no judge.

## Overall: FAIL

Only reader 1 (condition dial) fails under the strict reading. The three bars are equal to the note. The post-mortem fix (L4427) closes the pulse-kind gap.

## Could not verify

- Whether the Employment measure matches s04p_proxy.py:76 (not read).
- Licence terms for SENTiVENT, MN-DS and CheckThat (not in scope).
- Whether the T274 dev.ids hash is still the frozen one (not checked).
- Which copy of each duplicate MN-DS row the note used (first occurrence reproduces the note's numbers).
- Whether the note's run timestamps are before any run (ledger order only; no run logs read).
