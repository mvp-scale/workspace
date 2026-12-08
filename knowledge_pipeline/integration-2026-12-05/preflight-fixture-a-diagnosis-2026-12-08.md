# Pre-flight step A failure: diagnosis (read-only, 2026-12-08)

Session [S3] (Sonnet, configured default, not confirmed live). Nothing edited, no service started, CPU only, no hosted calls.

## Bottom line
INPUT DRIFT (not a regression, not a stale fixture in the code sense). The 4-5 fixture articles no longer have any body text in the news queue, so the replay reads a different (much shorter) input than the one recorded on 2026-11-21. Step A could not pass for any code today.

## Cause, in plain words
- The news queue keeps article text 7 days (`NR_KEEP_DAYS`, purge sets body to NULL). The fixtures were recorded 2026-11-21, so their text expired about 2026-11-28.
- `live_trace.py --replay-run` reads each article from the live queue (`/workspace/data/newsreader/queue.sqlite`, via `select_sql`, `QUEUE_DB` default in `flags_config.py`). If the body is gone it does not fail: `build_text` falls back to the teaser (0 to 356 characters), so the chain runs on a tiny text and returns different stage states.
- The fixture folder stores only the stage results (chain.jsonl, a/<seq>.json), not the article text, so the text cannot be re-read from it.

## Evidence
1. Queue now: `select length(body), length(teaser)` for the 5 fixture ids gives body NULL on all 5, teaser 0, 112, 356, 234, 99 characters. Fixture recorded body_chars 2737, 3527, 6521, 3312, 6265 (has_body True on all).
2. Input fingerprint: replay `text_sha1` differs from the fixture `input.text_sha1` on all 5 ids (e.g. 98a5bd6b: fixture 70a95e34bc, replay 4eb2f49760). Different input, so different stages are expected.
3. The pattern of differences fits short text: tags_bundles, span_rules go ran -> empty (nothing to find in a teaser); topic_landing, place_student, condition go abstain -> ran (the title plus teaser is short and confident). Nothing suggests changed logic.
4. Already diagnosed in the ledger: L3348 (2026-12-05, D70) says the queue read gave 0 body chars on all five fixtures and "part A cannot pass for any code"; L3502 (2026-12-07, T197) shows step A fails identically on a clean checkout of 7abdb22 (before) and the live tree (after), so it predates the recent code changes; L3926 (T224, window 106) is the refusal today.
5. Code history: 12 commits touch world-state/kit/live since 2026-11-21 (latest f7c3c38, 793f2ac, 3b16a10, 7abdb22 on 2026-12-06: g6 replay fixes, flags config, known-before reader off by default). The identical before/after failure in L3502 and the 10-of-10 equal replay on window 101 mean these commits did not change stage behaviour on the same input.
6. run.json: fixture code_hash d374be323ad5c401; runs-e2e-105 cf5b8e74c8f56701; runs-e2e-102 ab97826488983eeb. live_trace.py file_sha differs (fixture and 102 share 07c2cf55..., 105 is e5798c22...), so the code has moved, as the commits say. The first two model_sha entries shown (expert1_v6b_student.pkl, field_table.json) are identical in all three. I did not diff the full model_sha maps and did not run a replay pinned to the fixture's files. Not tested.

## What is not shown
- That windows 101 and 102 passed step A: I found no ledger line saying so. L3348 (12-05) already says A could not pass, so those windows most likely did not go through a passing A (or ran by another path). Not verified; unknown.
- Whether the changed code would also differ on the original full text: not tested, because the text is gone. The T197 before/after result (equal on 10 ids of window 101) is the nearest evidence that it does not.

## Safe fixes (all need an owner/recorded decision because they move a gate)
- Preferred: re-record the fixture from articles still inside the 7-day window and store the text with the fixture (or snapshot the 5 queue rows into a fixture `queue_rows.sqlite`; `QUEUE_DB` already supports replay from such a file). Then step A no longer depends on the live queue and cannot expire again. Note `simulation/build-knowledge-fixture.py` builds the knowledge fixtures in the same shape; I found no script named for regenerating `fixtures/parts/trace`, so confirm the builder before use. Do NOT regenerate without a ledger decision and a pre-stated pass line.
- Alternative: make step A report "not evaluable: text expired" instead of FAIL when body is NULL (honest label, as D70 did), and keep the gate for B to E. Also a gate change, so also needs a recorded decision.
- Do not lower or skip the gate to start a window, and do not run chain_windows.py until one of the above is decided.
- If the owner wants proof that the code did not regress: replay the same old and new code (7abdb22 vs the live tree) on a freshly snapshotted text; T197 already did this for 10 ids.

## Conclusion
INPUT DRIFT. Fixture text expired by the 7-day purge; the gate fails regardless of code.
