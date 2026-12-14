# Lanes: how we run the knowledge pipeline work in parts (owner direction 2026-12-14)

One cohesive pipeline, one record (the ledger), one shared view (the ledger viewer). The work is split into **lanes**. A lane has one goal sentence and one "done when" test, so a session can work it alone, and several lanes can run at the same time.

Shared rule for every tab: it reads the same ledger data and shows when that data was last refreshed. A stale view is flagged, never silent.

## The lanes
| Lane | Goal | Done when | Gate |
|---|---|---|---|
| `freshness` | Every tab shows the age of its data and flags stale data | All 7 tabs show "as of <time>"; stopping the refresh makes the stale flag appear within the refresh rule's time | Page file |
| `work-map` | Work shows in progress, ready and done live; Map shows what changed recently | A card changing state shows on Work within one refresh; Map lists the last 5 changes with before and after numbers | Page file |
| `quality` | One glance per stage: red, amber or green against an outside-truth bar, with the trend | The owner has named the one question Quality answers; each of the 7 stages has one row (bar, latest result, trend) in plain words | Page file; owner names the question first |
| `rules` | Each named rule shows enforced, watched or unchecked, with a violation count | Every rule has a status and its checker (or "unchecked"); a seeded violation changes a count | Page file |
| `knowledge` | The concept hierarchy and its evidence show on World news (cards T335 to T339) | T335 and T337 scored and visible for the Gulf story; T339 scored; T338 waits for the owner | Page file; T338 owner-gated |
| `training` | A written plan for a bigger, forward-looking BitMob training round | Plan with a pass bar per model and the up-front resource table, seen by the owner; no run started | Downloads, GPU and spend are owner-only |
| `gaps` | Close one open gap per stage (second wave: G2 G32 G8 G13 G15 G20 G24 G27) | Each gap has a scored card with a verdict from a different agent and an updated register row | Live-code fixes only under the standing rule in CLAUDE.md |

Page file = the viewer (`knowledge_pipeline/.ledger/viewer.html` and `knowledge_pipeline/simulation/wns_viewer_block.js`). Only one session edits those at a time.

## Ways to run
1. **One session, no lane:** `/go`. It takes the first startable lane on the board in GO.md.
2. **One session, one lane:** `/go gaps` (or any lane name). It works only inside that lane's cards and files.
3. **One lane with a finish line:** after `/go <lane>`, type `/goal <the lane's done-when sentence>`. The goal is a stop condition for that session: it keeps working until the condition holds, then clears itself. Use one goal per session, and word it as a test that can fail.
4. **Several lanes at once:** open 2 or 3 terminals in `/workspace`, one per lane, each with its own `/go <lane>` and `/goal`. Rules below.
5. **Sharding a big lane:** split it by stage or by card group and give each shard its own session and goal, for example `gaps` as `/go gaps` with the goal "gap cards for Read and Understand scored", and a second terminal for Extract and Connect. Keep shards on different scripts folders.
6. **One session with helpers:** for small mechanical jobs, one session runs Haiku agents plus MM3 checks and one Sonnet builds. Use the captain skill only for 3 or more independent paths.

## Rules for running lanes in parallel
- **Different files.** Two lanes never edit the same file. Page lanes (`freshness`, `work-map`, `quality`, `rules`, `knowledge`) take turns on the viewer files. `gaps` and `training` can run beside one page lane.
- **One ledger.** Write only through `node cp.mjs` (it takes a lock and chains each line to the one before). Never edit `ledger.jsonl` by hand.
- **Commits.** Only when the owner asks, with explicit file adds per lane, from any one session. Runtime state files, article text and trace folders stay out. Push is owner-only.
- **Each session ends with a handoff line** for its lane at the top of GO.md (status, next card, anything waiting on the owner), then stops.
- **Cost.** Two or three lanes at a time. Haiku and MM3 first for mechanical checks, one Sonnet builder per lane, Opus only when the owner asks. The loop rule in GO.md applies to every lane: arm a wake-up only while startable work or a running job remains.
- **Owner asks are batched** once per session, never one at a time.

## Quick start
```
Terminal 1:  claude   ->  /go gaps      ->  /goal Each stage has one scored gap card with a verdict and an updated register row
Terminal 2:  claude   ->  /go training  ->  /goal A training plan with a pass bar per model and a resource table exists and has been shown to the owner
Terminal 3:  claude   ->  /go quality   ->  (ask the owner for the one question first, then /goal ...)
```
After a session, check the board in GO.md and `cd knowledge_pipeline/.ledger && node cp.mjs ready`.
