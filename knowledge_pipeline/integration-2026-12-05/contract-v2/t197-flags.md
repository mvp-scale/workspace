# T197 flag inventory (before the change, from git HEAD)

Command (run in knowledge_pipeline/projects/world-state):
`git show HEAD:knowledge_pipeline/projects/world-state/live_trace.py | grep -nE 'os\.environ|os\.getenv|environ\.get'` and the same for live_trace_v4.py.
Result: 20 matching lines (live_trace.py 16, live_trace_v4.py 4), 20 distinct flag names read. Writes (not flags): live_trace.py:11 PYTHONHASHSEED, :13 OMP/MKL/OPENBLAS_NUM_THREADS, :14 CUDA_VISIBLE_DEVICES and WORLD_GPU setdefault.

| flag | file:line (HEAD) | type, default |
|---|---|---|
| PYTHONHASHSEED | live_trace.py:10 | str, unset (re-exec unless "0") |
| THREADS | live_trace.py:12 | int, 4 |
| QUEUE_DB | live_trace.py:23 | str, /workspace/data/newsreader/queue.sqlite |
| ALLOW_NO_LANDING | live_trace.py:100 | str, unset |
| ALLOW_NO_RERANK | live_trace.py:108, 111 | str, unset |
| JOURNAL_DIR | live_trace.py:316, 383; live_trace_v4.py:34 | str, unset |
| START | live_trace.py:317 | float, time.time() |
| DURATION | live_trace.py:317 | float, 3600 |
| POLL | live_trace.py:317 | float, 15 |
| PAGE_DIR | live_trace.py:318 | str, /workspace/demo/mockups/structure-live |
| TIME_SINCE | live_trace.py:378 | str, unset (now - 7200) |
| TIME_IDS | live_trace.py:379 | str, unset |
| TIME_SKIP | live_trace.py:391 | int, 2 |
| LT_SLOW_CLOCK | live_trace_v4.py:25 | str, "1" |
| LT_V4_G4_DIR | live_trace_v4.py:41 | str, unset |
| LT_V4_JOURNAL / FEWNERD / CLAIMS / IDENTITY / CONTRADICTIONS | live_trace_v4.py:32-33 (read_flags, name built by env_name) | "1" == on; defaults 1,1,0,0,0 |

Now: all reads go through flags_config.py (env > flags.json beside it > default). `python3 t197_flags_test.py` greps both files and HEAD.
