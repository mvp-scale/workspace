# T289 report: replay pin, evidence spans, compact store (builder [S3], 2026-12-12)
Rules followed: BUILDER-RULES.md; `check_register.py T289` printed OK (2 spend notes, 1 NOTE that the A2 replay baseline is unmeasured: measured here). CPU only, no ledger write, no commit, no hosted call, no mm3, no service. SEAL-A and SEAL-B not read. Window 107 only read (no file in it is newer than my first edit). Outputs in /workspace/data/probe-runs-v2/t289-store/ (git-ignored data). No article text printed.

## 1. Replay (pass line: at least 7 of 8 equal after masking; missing module stops with an error)
Finding (READ): the path masking and the missing-module stop are ALREADY in the live code (commit 7abdb22 "g6 replay fixes", slow_consolidate.py:20-27 `canon_path`, consolidate.py:274-279 `SystemExit` unless FACT_JOIN=lemma). foundation-map section 3 item 5 and "Replay isolation" describe the state before that commit. So no live edit was needed for (a).
Measured first on one file: sealed window 107 consolidated.json holds the placeholder `<out>/ticks.jsonl` 972 times and the real output path 0 times (`grep -c`); same for all 8 files (0 occurrences of the folder path; the folder path appears only in slow_consolidate_run.json, 7 times, which is the manifest and is not one of the 8 compared files).
Commands (each about 25 s, one process, no heartbeat needed): `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B projects/world-state/slow_consolidate.py --trace <w107>/trace --out /workspace/data/probe-runs-v2/t289-store/rep1` and `.../rep2`.
| file | rep1 = rep2 | = sealed Dec 8 file |
|---|---|---|
| consolidated, educate_index, evolved, knowledge, resource_snapshot, resource_state, truth, ticks.jsonl | 8 of 8 equal (sha256 of raw bytes, no mask needed) | 8 of 8 equal |
Result: 8 of 8 equal, prediction (at least 7) held; no unequal file, so no cause to list. The 6-of-8 baseline in the foundation map is not reproduced with the current code and the venv python.
Guard test: same command under the system `python3` (no numpy) into guard-test/: exit code 1 in under a minute, message "fact_join unavailable: ModuleNotFoundError: No module named 'numpy' ... Stopping: no silent fallback" (guard.log); no consolidated.json written. Gap found, not fixed (outside D78): slow_consolidate_run.json in that folder still says `"state": "running"` after the stop, because SystemExit does not update the manifest.
Pin: the runner uses the venv python; the docstring still names `python3 slow_consolidate.py` (not edited).

## 2. Spans
(a) Claim quotes (pass line 4,540 of 4,540): literal check against window 107 text in build_store.py: text[qs:qe] == quote for 4,540 of 4,540, `quote in text` 4,540 of 4,540. By construction (T288 report), now verified independently.
(b) Offsets, the live edit. Re-measured baseline on w107 with gates-t205/q34_offset_check.py (q34-w107.txt): 5,468 of 6,002 quoted spans equal their slice (91.10 percent; w104 baseline 4,511 of 4,893, L3596); all 534 misses are structure_pack.placed_spans (exact 184, side 113, up 237). Cause (READ, live_trace.py:259-265): `word` holds the LEMMA ("argument") while start/end point to the surface word ("arguments"); the offsets are right, the quoted word is not literal. Fix: add a field `text` with the surface slice to each placed span (2 lines, live_trace.py:260 and 265); `word` unchanged, offsets unchanged.
Test: replay_spans.py re-runs Chain.trace (read only, QUEUE_DB = the window's queue_rows.sqlite) on the 54 rows: text equal to the sealed text 54 of 54; placed spans 2,185 (= 831+460+894, same as sealed); offsets and `word` identical to the sealed file for 54 of 54 items; `text[start:end] == span.text` for 2,185 of 2,185. The sealed window files keep the old records (not rewritten); new runs carry `text`. q34_offset_check.py still compares `word` and would still report the old misses on the new files: it needs `x['text']` for placed spans (not edited).
(c) DEV answered topics (pass line: every answered topic cites a span that resolves to text; baseline 0 of 98 traced, L3725/L3655). NOT a live fix: the T275 stand-in reader and the live decider emit no span pointer, and adding a decider pointer is a larger live change than the two lines above, so I did not touch it. dev_topic_spans.py cites one span per answered DEV item offline. Rule: among the sentences of the fed text ((title + ". " + content)[:500], spaCy sentencizer, 40+ chars as in pack_view), the sentence with the highest bge-small cosine to the best card under the ANSWERED level-1 code. Result at the T275 chosen cut 551: 744 of 1,084 DEV items answered (661 without human interest, equal to dev-curve.json n 661); 744 of 744 cite a span that resolves to non-empty text equal to the slice, and the fed text rebuilds from the source row 744 of 744. At the default cut 633: 626 answered, 626 resolve. Files: dev-topic-spans.jsonl (ids, offsets only). CAVEAT: this passes by construction (offsets come from the same text); whether the cited sentence is the real evidence is NOT measured. The "live answers carry a span" half of the line is not done.

## 3. Store (window 107 text 145,184 B, recomputed from a/*.json = T288's number; 4,540 claims, 54 articles; 1,043 distinct sentences)
Encoding: compact JSON (separators ",:", UTF-8), per article `sents` table (quote text stored once per distinct sentence) and claim rows as arrays. Bar unchanged: above 1.0 times text = FAIL; 0.50 times (72,592 B) = reported target.
| form | what it is | bytes | ratio | claims kept | passes 1.0 | meets 0.50 |
|---|---|---|---|---|---|---|
| A full record | all 4,540 claims, s,p,o, attrs, neg, modal, attrib, said_by, passive, sentence index, quote text once per sentence with offsets | 579,706 | 3.993 | 4,540 | FAIL | no |
| B subject+object only | A restricted to claims with both subject and object | 509,690 | 3.511 | 3,582 | FAIL | no |
| C claim text + offsets | s,p,o per claim, sentence offsets only, no quote text, no flags | 286,150 | 1.971 | 4,540 | FAIL | no |
| D selection, 8 per article | rule below, form A fields | 69,365 | 0.478 | 383 | pass (size only) | yes |
(D5: 51,455 B, 0.354, 255 claims; D10: 80,010 B, 0.551, 460 claims, misses 0.50. Same rule.)
Rule D (stated before looking at the size): keep at most N claims per article; score each claim by CONNECTEDNESS = number of other claims of the same article that share its subject or object string (case-folded); rank by connectedness descending, then claims with both subject and object first, then first mention; keep the top N in text order. N=8 chosen as the middle of the 5 to 10 range in L4349; 39 of 54 articles have more than 8 claims; kept 2 to 8 per article.
What each form loses:
- A: nothing from the claim records; keeps no raw text but also no span outside quoted sentences. Bigger than 428,237 B in T288 because it also keeps flags and offsets for each claim.
- B: 958 claims dropped (those with no subject or no object, 21.1 percent); 1 article has no claim left (53 of 54 articles have claims); flags kept for the kept claims.
- C: drops quote text (needs the raw text to resolve a quote: it does NOT meet "raw text not needed"), attrs, negation, modality, attribution, said_by, passive for all claims; 2,390 of 4,540 claims carry at least one of these (attrib non-null counted); a negated claim reads as affirmed. No claims dropped.
- D8: drops 4,157 of 4,540 claims (91.6 percent), 54 of 54 articles keep at least 2; keeps flags and quotes for the kept 383; 173 of the 2,390 flagged claims kept. The rule favours the claims repeating the article's main names; it is not shown to keep the facts a question needs. SIZE-ONLY until the pull-out test T291.
Prediction (L4349): three unfiltered forms fail 1.0 times, held (3.99, 3.51, 1.97; the offsets form was predicted about 1.4, measured 1.97, a miss on the number, not on the pass or fail); only the selection form passes, held.
SQLite FTS5: sqlite3 with FTS5 works (Python build used; one MATCH query ran). store-A.sqlite (tables for sentences and claims plus contentless FTS5 index over s,p,o with columnsize=0) is 1,179,648 B = 8.125 times the text: it would help SEARCH (find claims by word without scanning), not SIZE; for a size target use JSON of a selection form. Not tested: FTS5 on form D.

## READ vs INFERRED
READ: file sizes, hashes, counts above (each from a command in this folder; builds were run twice with the same bytes); live code lines cited; ledger L4305, L4349, L4351, L3655, L3596.
INFERRED: that the foundation-map 6-of-8 result was before commit 7abdb22 (dates agree, not tested by checking out the old code); that cited DEV spans are meaningful evidence (not measured).

## Context7
- /explosion/spacy (version note: 3.8 not indexed, current docs served): `nlp.add_pipe("sentencizer")` on a blank English pipeline gives Doc.sents without a parser; spaCy in the venv ran it.
- /websites/sqlite_docs: FTS5 `content=''` (contentless) and `columnsize=0` options and shadow tables; used in the store-A.sqlite test (the query ran).
- For standard-library JSON/sqlite3 behaviour I ran the code instead.

## Live edit and undo
Edited ONE live file: projects/world-state/live_trace.py (two lines; backup scripts/t289-store/backup/live_trace.py). Undo: `cd /workspace/knowledge_pipeline && git checkout projects/world-state/live_trace.py`. A running live process keeps the old code until restarted (I did not restart anything).
```
-  sp_out.append({"start": t.idx, "end": t.idx + len(t.text), "word": t.lemma_.lower(), **info(...)})
+  sp_out.append({"start": t.idx, "end": t.idx + len(t.text), "word": t.lemma_.lower(), "text": t.text, **info(...)})
-  if k in tset and info(k): sp_out.append({"start": w[0].idx, "end": w[-1].idx + len(w[-1].text), "word": k, **info(k)})
+  if k in tset and info(k): sp_out.append({"start": w[0].idx, "end": w[-1].idx + len(w[-1].text), "word": k, "text": doc.text[w[0].idx:w[-1].idx + len(w[-1].text)], **info(k)})
```
Not edited: slow_consolidate.py (no change needed), consolidate.py, the decider, q34_offset_check.py, the 1,405 ner_fewnerd mentions (offset-only by design; they carry no quote).

## Did not do
Pull-out test or any claim-quality measure (T291); SEAL-A/B; a live decider pointer for topic answers; rewrite of sealed window files; fix of the stale manifest state after a guard stop; update of q34_offset_check.py; FTS5 on a selection form; any ledger line, commit or mm3 check.

## Commands (all from /workspace, CPU)
replay_spans.py (run from projects/world-state), dev_topic_spans.py, build_store.py: `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t289-store/<script>`; Q34: `.../gates-t205/q34_offset_check.py <w107>/trace --list-fails`.
