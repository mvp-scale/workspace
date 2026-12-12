# T287 report: 300-story pilot (builder [S3])
Run 2026-12-12, CPU only (CUDA_VISIBLE_DEVICES empty). Files: freeze.py, run.py, analyse.py, last-run.json (this folder). Article text and the window live in /workspace/data/probe-runs-v2/t287-pilot/ (git-ignored, never committed).

## What I did
1. `python3 -I -B scripts/t284-register/check_register.py T287` printed `OK: T287 row complete`.
2. Freeze (`python3 -I -B freeze.py`, read-only on /workspace/data/newsreader/queue.sqlite, seed 287). Eligible = ready, found in last 7 days, non-empty story key / source / title, body-or-teaser of 40+ characters: 14,973 rows, 14,854 keys, 99 keys with 2+ distinct publishers (201 rows). Pick: all 201 rows of those 99 keys, plus 99 single-publisher stories drawn with `random.Random(287)` from the id-sorted list, = 300, sorted by (ready_at, id). Files, mode 444, written before any reading: stories.jsonl sha256 04e323cb625c5004b19a3638b1661c2a52905ff8e24572cda8458f999fc72f6c; queue_rows.sqlite sha256 70e4e6ea650a62d3908fb24419fbcfdbc04f826fe6438ce3c44015db01da6990 (both also in manifest.json, frozen_at 2026-12-12T16:23:56Z). run.py re-checks both hashes before it starts; I re-ran sha256sum after the run: same.
3. Run (`python3 -I -B run.py`): the existing live_trace.py with QUEUE_DB = the frozen sqlite, START=0, PAGE_DIR = window/, its own journal dir (the shared journal is untouched); it read the 300 rows one at a time, then run.py stopped it by verified PID (SIGTERM, rc -15, cmdline and environ checked) at 300 lines. Then the existing slow_clock.py (claims, direction, change, heads, identity_g4, contradictions) over the window, one story at a time, state done. Heartbeat job t287-pilot via kit/live/hb_cli.py start and finish. Hard stop was 40 min; never reached.
4. Numbers: `python3 -I -B analyse.py` (prints and writes last-run.json). Re-run a second time: last-run.json byte-identical (cmp).

## Numbers (command: analyse.py unless noted)
- Read: 300 of 300 traced by the chain (0 skipped), 300 of 300 slow records. Wall time 11.12 min total (chain 1.90 min incl. 16.9 s model load, slow 9.13 min incl. 14.8 s load) from run-log.json; sum of per-story seconds 10.27 min.
- Seconds per story = chain `total_ms` (chain.jsonl line) + slow `ms.total` (slow.jsonl), both per story. Combined: median 1.79 s, p90 3.714 s (nearest rank), max 7.483 s. Chain alone: median 0.25, p90 0.609. Slow alone (the same quantity as the MEASURES.md baseline 2.80 / 5.59): median 1.617, p90 3.172, max 6.568.
- Over 5.59 s: combined 3 of 300 (per 100 stories in frozen order: 0, 2, 1); slow alone 2 of 300 (0, 1, 1).
- Publishers: rule = lower(trim(items.source)); key = items.story (title-only key, nr/store.py). In the 300: 99 keys with 2+ distinct publishers, 201 stories in them. Cross-check by an independent one-liner on stories.jsonl printed `99 201`.

## Pass lines (owner judges)
1. Saved locked with sha256 before reading: MET (mode 444, hashes above, frozen 16:23:56Z, run started after).
2. 300 of 300 within 40 min: MET (11.12 min).
3. No more than 10 of every 100 over 5.59 s: MET (max 2 in any block of 100, combined; 1 slow alone).
4. Run prints how many of 300 came from 2+ publishers: MET, 201 stories in 99 keys (analyse.py prints it; the run itself, run.py, does not, analyse.py does).

## Things to know
- First launch failed at once (`-I` hid the script folder, flags_config not found); nothing was read, the empty window folder was removed (rmdir), the heartbeat shows one early "done" for t287-pilot, then the fixed run. run.py now starts live_trace and slow_clock with `-B` only (not `-I`).
- Count differs from MEASURES.md (102 keys / 207 stories) because my eligibility filter (text of 40+ chars, ready) leaves 99 / 201. Not the same query as F3.
- The chain's own journal field `publishers` is cumulative as stories arrive, so it shows 2+ on 83 stories (the second and later arrivals); it is not the 201. I report the frozen-file count.
- Key is title-only: same-headline different stories merge (F3 caveat), so some of the 99 may be syndicated copies or unrelated same-title stories. Not checked.
- Slow records' claims quality, identity_g4 state and whether every part state is "ran" vs "abstain" were not examined.

## What I did NOT do
No ledger write, no commit, no service start or stop, no hosted model, no MM3, no GPU. Context7 not used: no library behaviour is claimed (INFERRED: the only library facts used are in the existing scripts, read at live_trace.py and slow_clock.py). I did not check claim or read quality. I did not touch the news queue service or the shared journal. The existing chain_windows.py was not used because it writes a ledger note and runs a gate; I called its two steps directly.
