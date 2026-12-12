# STREAMS (Phase 1, 2026-12-12). Full table with receipts: phase1/streams.md (14 streams, 8 conflicts). Condensed here.
Receipt = ledger line, file, or command run today; INFERRED otherwise.

| # | Stream | Owner | Status | Stage | Receipt |
|---|---|---|---|---|---|
| 1 | Topic reader and cards T274 to T283 | main session, Sonnet builders; owner holds T280, T281 | T274 done; T275 DEV step scored MISS; SEAL-A untouched; T276 to T283 not started (INFERRED, no later ledger lines) | Understand to World state | L4282; L4289; L4290; MERGED.md |
| 2 | Ledger tool and loop (cp.mjs, viewer :18766) | main session; T230 owner-held | serving, 4292 lines | all | GO.md:4,15; curl :18766/data |
| 3 | Live feed (newsreader :8140, poll_live.py) | automatic | up; nothing downstream consumes it on a schedule | Read | ps; runs-live/poller.json |
| 4 | Health, improvement loop, sweep | automatic | health BROKEN, console :8100 not answering | all | runs-live/health.json; curl :8100 = 000 |
| 5 | Chain windows | main session | 108 trace only, 107 trace only, 106 refused, 102 complete:false; none since 12-08 | all | window.json 106; foundation-map |
| 6 | Viewer pages (v3 to v6, world-news in two places) | main session | all dated 12-08 or earlier; which copy is live INFERRED | Decision, status | ls viewer-redesign |
| 7 | World News page | reference per owner | run-status page (speed, answered vs abstained), built on window 105 data of 12-07 | all | phase1/world-news.md |
| 8 | BitMob heads and training | main session; GPU and Kaggle owner-gated | 13 of 29 build gates pass; no retrain scheduler; teachers Haiku 70,395, Sonnet 55,500, Gemma 47,513 | Understand, Extract | engine-bitmob-breakdown B.6, B.18 |
| 9 | Resident CPU services (cpu_engine, pulse_reader :8023) | automatic | running | Understand | ps |
| 10 | Contract v2 (branch contract-v2-release) | owner (release owner-only) | commits "Not pushed" | all | git log; CLAUDE.md |
| 11 | Engine/BitMob build-loop plan (28 aspects) | main session | 5 addressed, 10 partly, 13 not; no cards against the 13 | build side | THREE-PHASES.md:14 |
| 12 | Three-phase plan and Fable strategy | owner-named | Phase 1 (this) | planning | L4291; L4292 |
| 13 | Older consumer (World Engine, Clef) | none | reference only | none | CLAUDE.md |
| 14 | kev/, jeff/, jevbench/ | separate repos | not touched | build | CLAUDE.md |

## Overlaps and conflicts
1. Topic bar: DEV 0.884 (L4289) vs held-out 0.790 (L3675); MM3-0934 says the clean slice is item-clean, not publisher-clean. T275 and T283 both spend SEAL-A once. Competing bars in streams 1 and 8.
2. Monitoring: health says BROKEN while the chain is idle; the 12-08 breakdown cites an ACTIVE verdict. A stale monitor, not a measured fault.
3. No full-window run since 12-08, yet cards T276 to T283 and viewer pages assume window data; Knowledge, Connect and World state cannot be re-scored.
4. Four viewer folders and two World News copies; the owner's "reference" run is not named by id (L4291).
5. T280 and T281 wait on the owner and block the Knowledge and World state cards (GO.md:8).
6. Automatic writers dirty the git tree (training.json, runs-live/*) that the main session commits from (explicit git adds needed).
7. Retrain trigger has no scheduler while 20,355 stories are queued; the feed (3) feeds nothing downstream.
8. All streams land on an unpushed contract branch; release is owner-only.
Not found as a stream: nothing runs Connect, Knowledge or World state on live news; they are served by offline scripts and the page only.
