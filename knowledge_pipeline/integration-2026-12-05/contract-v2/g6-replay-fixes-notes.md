# G6 notes (S3 builder, working copy only; live tree untouched)
Apply: `cd /workspace/knowledge_pipeline/projects/world-state && patch -p0 < g6.patch`. Tests: `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python test_g6.py` (synthetic data only; needs numpy for the live_trace import). All 8 checks PASS; all four files py_compile.
W = a finished window's trace folder (chain.jsonl inside).

## 1. Build time out of the sealed snapshot
- File/function: resource_truth.py build_snapshot(trace, out, trace_label=None). Dropped "built_at". (ledger_split.py line 270 is the ledger.json writer; the --state path used by slow_consolidate returns before it, so it is untouched. truth() snapshot is written by resource_truth, not ledger_split.) The snapshot's "trace" field also held the absolute path; slow_consolidate now passes trace_label=".".
- Behaviour: resource_snapshot.json has no clock and no folder path. Run manifest slow_consolidate_run.json still has started/ended/seconds.
- Test: `python3 slow_consolidate.py --trace W --out /tmp/r1; ... --out /tmp/r2; (cd /tmp/r1; sha256sum *.json) vs r2` expect 8 of 8 equal (excluding slow_consolidate_run.json; check the F1 list of 8 sealed files).
- Risk: other readers of snapshot "built_at" (grep found none). Standalone `resource_truth.py --snapshot` also loses built_at.

## 2. Relative paths
- File/function: slow_consolidate.py: new canon_path(), globals TRACE_ROOT/OUT_ROOT, write(), truth(), knowledge() "window", main() (manifest, item/store/tick "file" fields).
- Behaviour: under the trace folder -> "chain.jsonl", "g4/store.jsonl"; under the output folder -> "<out>/ticks.jsonl"; under the pipeline root (journal) -> "<root>/runs/journal/journal.jsonl"; manifest/outs "file" = relative to W (out may be "slow_consolidate"); knowledge "window" = ".". consolidate.py/evolve.py are not edited: the file fields are rewritten after loading (items, stores, ticks).
- Test: `cp -r W /tmp/copyW; python3 slow_consolidate.py --trace /tmp/copyW` vs the original folder's output: sha256 of the 8 sealed files equal; `grep -c "/workspace\|/tmp" consolidated.json` = 0.
- Risks: not verified on real data (none available). Paths I could not see may still sit in resource_state.json (copied from ledger_split state) or evolved.json; grep for the absolute path after the first real run. If the journal is outside ROOT the path stays absolute. Consumers that open "file" values from the outputs (none found by grep in this folder) would need the base.

## 3. Fact-join model cannot load: stop
- File/function: consolidate.py _scorer(). Two cases now raise SystemExit (non-zero): (a) fact_join import or Scorer() raises; (b) Scorer.mode == "no-embedding" (the e5 embedding did not load: the quiet case under the system python3). Message "fact_join unavailable: ... (scorer model file <fact_join.MODEL_PATH>, embedding model <fact_join.EMBED_MODEL>)" with names read from the fact_join module; no new hard-coded ids.
- FACT_JOIN=lemma still selects the lemma rule on purpose (unchanged, recorded in the join mode text).
- Test (fault injection): `CUDA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 python3 slow_consolidate.py --trace W --out /tmp/f` with the model hidden (e.g. run under /usr/bin/python3, or temporarily point fact_join's cached model away on the copy); `echo $?` must be non-zero and stderr names the model. Real-model run must still exit 0.
- Risks: any caller that ran consolidate under the system python3 and relied on the lemma fallback now stops (set FACT_JOIN=lemma for that). If only the embedding is absent but the author intended cos-free scoring, it now stops too; that is the requested behaviour.

## 4. Window keeps its queue rows; replay from them
- File/function: live_trace.py: QUEUE = $QUEUE_DB or the live path; new keep_open(), keep_row(); main() opens <TR>/queue_rows.sqlite and calls keep_row(kc, row) after each row is traced.
- Design: (1) QUEUE_DB is read at import, so every reader (select_sql, read_info, timeit, replay_run, source_adapters via LT.QUEUE) switches together; unset = byte-identical behaviour. (2) The copy has table items with the columns this reader selects (ALLOW + depth, reason, words; same names and one primary key id); forbidden columns are not copied. (3) Rows are saved after trace() with INSERT OR REPLACE and commit, a copy failure only prints to stderr. (4) found_at and the counts queries are live-loop only and are not needed for replay. (5) main() reading from a copy (QUEUE_DB set) also writes its own copy: harmless.
- Test: after a live window: `ls W/queue_rows.sqlite; sqlite3 W/queue_rows.sqlite "select count(*) from items"` = traced+skipped rows. Replay with no network and the live queue empty: `QUEUE_DB=W/queue_rows.sqlite CUDA_VISIBLE_DEVICES= python3 live_trace.py --replay-run id1,id2,...` (20 ids from chain.jsonl); compare REPLAY_JSON with an earlier replay or the chain's stage states.
- Risks: windows already written before this change have no copy (back-fill from W/a/N.json "text" is a separate step); the copy holds article text, so it must stay under the git-ignored data/run folders and obey the 7-day text rule decision (retention is now the window's, owner to confirm); a row whose text changed in the queue between read and keep is not an issue (same moment); disk +~ article text per window.


## Added by the main session after running it on the F1 window (2026-12-06, copy outside the live tree)
- Fix to change 4: the progress counters in `live_trace.py` read a `found_at` column that the saved queue copy does not keep; they are now skipped when the column is absent (without this the replay stopped with `no such column: found_at`).
- Results on the F1 window (303 stories, private folder, hashes and counts only were read): consolidation replays A and B in the window's own folder and C on a copy of the window in another folder give identical bytes on all 8 sealed files (8 of 8, twice). With the fact-join model file broken the run exits 1 and the message names the scorer model file and the embedding model. A fast-chain replay from the saved queue rows with networking removed matches the live run on 132 of 132 stories (state and decider), the first 20 included. Patched against unpatched replay on the same input: every remaining difference is a path-valued field (`source` 9,580, `stores` 2, `window` 1), absolute before and relative after; knowledge content is unchanged.
- Not tested: windows written before this change have no saved queue copy; the saved copy holds article text, so its retention is the owner's call.
