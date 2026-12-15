# T338 Plan: how concepts and developments persist across days

Read-only plan. Nothing here was changed or started. Written 2026-12-15 by the T338 builder. Paths are under /workspace/knowledge_pipeline unless stated; windows are under /workspace/demo/mockups/structure-live/. "Window" = one run folder `demo/mockups/structure-live/runs-e2e-<n>` (one batch of stories). Reasoning is marked "Reasoning:"; everything else was read or run (GET only).

## Short answer

Today nothing keeps a concept or a development from one window to the next. Each window rebuilds its concepts and developments from scratch from its own files, under ids that mostly do not match the next window. The only store that really lasts across days is the story journal, and it holds stories, not concepts. So "new since your last look" cannot be true across windows yet. The page says so itself: "This page has no reader mark yet" (`simulation/wns_viewer_block.js:338`).

## Part 1. What the store keeps today and what it loses

| # | Place (file or process) | What it holds | Who writes it | Who reads it | How long it lasts | What makes it vanish |
|---|---|---|---|---|---|---|
| 1 | Bench process, in memory: `WIN` window cache and `G` graph (`simulation/raw-units.py:17`, `_load_window` ~L146, `reset_trace` L373-376, `reset` L377-383) | Per loaded window: read cursor `pos`, graph `g`, `served` set; `G` = merged unit graph with `nodes`, `pulled`, `seq` (`projects/world-state/raw_core.py:44-55`) | Bench on each GET (`server.py` L249-296) | Same bench, the World news page via the viewer forwarder | Until the bench process stops | Bench restart, `/api/raw/reset` (GET or POST, `server.py:294,298`). Reset empties it. |
| 2 | Bench durable node log `runs/g4/raw-units-nodes.jsonl` (`raw_core.py:38-43`, `Graph.merge` L56-62, replay L47-52) | One line per graph change (key, article, publisher, label, topic). Replayed at start so a restart brings the graph back | `Graph.merge` (append, fsync) | `Graph.load_durable` at bench start | Survives a restart | A reset moves it aside to `runs/g4/archive/<name>-<epoch>` (`raw-units.py:381-383`). Today `runs/g4/` holds only `archive/` (7 moved logs, Nov 20-21; `ls` run). So the live file does not exist now. UNCONFIRMED: what the running bench holds in memory. |
| 3 | `trace/chain.jsonl`, `slow.jsonl`, `g4/` in each window (`kit/live/chain_windows.py:3-5`) | Per-article stage outputs for that window | `live_trace`, `slow_clock` | Everything below | As long as the folder exists | Nothing deletes it. Local to one window by design (a new folder per run, `chain_windows.py` header). |
| 4 | Slow consolidation store `<window>/trace/slow_consolidate/` (`consolidated.json`, `knowledge.json`, `evolved.json`, `resource_state.json`, `ticks.jsonl`, `truth.json`, `educate_index.json`) | Assertion edges with fragments and sources, IPTC concepts, capability graph, residual nodes (`slow_consolidate.py:4-13`) | `projects/world-state/slow_consolidate.py` `main` (L260-307), run as step 3 of `chain_windows.py`; the bench also builds `area:<key>` windows on first request (`server.py:6`) | Bench (`raw-units.py:301-308`), `concepts_v0.py`, `developments_v0.py` | Permanent on disk, one copy per window. Only 8 of the run windows plus 4 `area-*` folders have one (`ls`); newest window runs-e2e-109 has none (`/api/raw/window` says `consolidated:false`). | Overwritten if that window is consolidated again. Never merged with another window. Its inputs are named in the header as read-only, and it is sealed by sha256 (no clock inside). |
| 5 | `evolved.json` and the `--prev` option (`slow_consolidate.py:2,286-287`; `evolve.py:48`) | Residual clusters with versioned labels | `evolve.py` | next consolidation | Only if someone passes `--prev <old evolved.json>` | `chain_windows.py` never passes `--prev` (grep: no match). So the one built-in carry-over hook is unused. |
| 6 | Concepts feed, built on request (`concepts_v0.py` `build`, record at L686-687) | Per concept: `id`, `label`, `kind`, `state`, `owners`, `facts`, `first_seq`, `last_seq`, `edge_ids`, card | `concepts_v0.build` via `GET /api/raw/concepts` (`server.py:268`) | World news page (`wns_viewer_block.js` `wnConceptCard`, L293-338) | Not stored. Recomputed per request. `first_seq` and `last_seq` are positions inside the window, not dates. | Window change: a different window gives a different list. |
| 7 | Developments feed, built on request (`developments_v0.py`, `carry_ids` L306-330, `members_of` L300-304) | Development `id` = `dev:` + sha1 of sorted member article ids (L291), `first_day`, `last_day`, `days`, members | `GET /api/raw/developments` (`server.py:278`) | World news page | Not stored. `carry_ids` keeps ids only between cuts of ONE window (`developments_across`, `raw-units.py:328-336`). | Window change. Ids are a hash of the members, so a different batch gives a different id. |
| 8 | Story journal `projects/world-state/runs/journal/journal.jsonl` (written by `journal.py` `Durable`, L43) | 1,278 lines: one per article, `kind` first/copy/republished/generic_title/no_key, `day`, `source`, story key, `gseq` (run-wide counter). Days span 2025-05-20 to 2026-12-14 (15 distinct days, my count). | `journal.py` during `live_trace` | `slow_consolidate.py` (`runs/journal/journal.jsonl`, L273) | Permanent, append-only, crosses windows | Nothing deletes it. It holds articles only. No concept, claim or development ids. |
| 9 | Sighting log `projects/world-state/runs/pulse/int-i7/sighting_log.jsonl` (`sighting_store.py:1-30`) | 31,195 rows: sightings of stories, assertions, contested, capability with `window`, `kind`, `ref`, `art`, `owner`, `date_kind` | `sighting_store.py` (one-off rehearsal scripts: `t195_backfill.py`, `sighting_rehearsal.py`) | Checks only (`repeat_census.py`, `t195_*`) | Permanent, but built by hand from past windows. Default path `runs/sighting/` does not exist, so no live writer is running (`ls` run). | Not fed by `chain_windows.py` (grep: no match). |
| 10 | Viewer "New since your mark" (`wns_viewer_block.js:338`) | A list of concepts whose `first_seq` equals the last article of the one window on screen | Page, in the browser | Reader | Until the page is reloaded. There is no mark: `localStorage` count in the file is 0 (grep). `WN` state is a plain object (`L46`). | Reload, window change, source change. |
| 11 | Newsreader queue `data/newsreader/` (`/workspace/newsreader/README.md:12`) | Article text and metadata | newsreader | live_trace | Text deleted after `NR_KEEP_DAYS` = 7 days; metadata stays | Day 8. Fragments in `knowledge.json` keep the sentence (`fragments[].sent`), so quotes survive; re-reading the full text does not. |

### How stable are the ids between windows (commands run)

I fetched `GET :18770/api/raw/concepts` and `/developments` for runs-e2e-101, -102 and -107 and compared ids.

| Id | Built from | Same id in the next window? (measured) |
|---|---|---|
| Concept (`concept:<phrase>`, `person:`, `org:`, `place:`, `iso:XX`, `resource:<name>`) | The surface text or code (`concepts_v0.py:136`, `raw_core.py` "iso:" + code) | By name, so the same phrase gives the same id. 101 vs 102: 196 of 1,065 and 1,412 concept ids match. 102 vs 107: 48 match, mostly `iso:` and `resource:`. Stable only where the thing has a code or a fixed name. Reasoning: windows differ in size (464, 904 and 54 articles), so a small window covers few concepts. |
| Development (`dev:<sha1 of member article ids>`) | The member set | 0 of 96 and 147 ids match between 101 and 102. Not stable. |
| Edge or slot id (`knowledge.json` edges, 12 hex) | sha1 of the set of member keys (`consolidate.py:323-347`, `sid = h("slot \| " ...)`) | 15 of 11,447 and 15,450 match. Not stable. |
| Edge `anchor` (e.g. `concept:forecast`) | The name | 1,185 anchors shared between 101 and 102. Stable enough to match on. |
| Article id (sha256 of the item) | Content | Stable. It is the key of the journal (`item_id`). |

## What a reader of "what changed since my last look" needs, and whether it exists

| Need | Exists? |
|---|---|
| A mark: when the reader last looked | No. Not in browser storage, not in any file. |
| A list of concepts, developments and claims as they stood at that mark | No. Every feed is recomputed; nothing is saved per window or per day beyond the window folders. |
| A match between "the concept then" and "the concept now" | Partly. Names and `iso:`/`resource:` ids match; development and edge ids do not. |
| First seen and last seen as dates | Partly. Concept `first_seq`/`last_seq` are positions in one window, not dates. Real day values exist, but not on the concept: `consolidated.json` edges carry `days` (e.g. `["2026-11-22"]` on the first edge of runs-e2e-101), `chain.jsonl` lines carry `published` (`2026-11-21T19:37:23Z` on seq 0), the journal carries `day`. `knowledge.json` edges carry NO `days` (all 11,447 edges of runs-e2e-101 have only anchor, fragments, independent, kind, object, predicate, publishers, slot, strength, subject; a fragment has only art, pub, sent). |
| Count and sources | Yes inside a window (`facts`, `owners`, `fragments[].pub`), not across windows. |

## Part 2. The change list (smallest blast radius first)

Windows live at `/workspace/demo/mockups/structure-live/runs-e2e-<n>/` (not under knowledge_pipeline/). Every row except the standalone script in B waits for the owner's yes (live pipeline code, a live store, the bench or the live viewer; CLAUDE.md "Owner only", ledger L4854). Row F is not a proposal and is not counted: the change list is A to E (5 rows).

### Where day values really come from today (one real record opened for each)

| Source | Field | Real record I opened |
|---|---|---|
| `/workspace/demo/mockups/structure-live/runs-e2e-101/trace/chain.jsonl` | `published` on each traced line | seq 0, The Hindu: `2026-11-21T19:37:23Z` |
| `.../runs-e2e-101/trace/slow_consolidate/consolidated.json` | `edges[].days` (list of dates) and `edges[].windows` | first edge: `days ["2026-11-22"]`, `windows 1` |
| same file | `observations[].day` | first observation: `2026-11-09` |
| `projects/world-state/runs/journal/journal.jsonl` | `day`, `item_id`, `source`, `kind` | line 1: `2026-11-21`, The Hindu, `first` |
| `.../runs-e2e-101/window.json` | `started` (when the window ran) | `2026-11-22T07:24:24Z` |
| `.../slow_consolidate/knowledge.json` | no day field on edges or fragments | keys listed above |

### The stored shape

Fields below marked "stored today" exist in a file now. Fields marked "derived, not stored today" are NEW: they would be computed by combining the sources above.

| Field | Status | Source |
|---|---|---|
| `id` (concept id such as `concept:forecast`, `iso:US`) and `kind`, `label` | stored today (feeds are rebuilt, but the id is in each feed record) | `concepts_v0.py:686` record, or the edge `anchor` in `consolidated.json` |
| `facts`, `owners` (counts) | stored today per window | same concept record |
| `first_seen_day`, `last_seen_day` | derived, not stored today | min and max of `consolidated.json` `edges[].days` for edges with that anchor (or `chain.jsonl` `published` of the articles) |
| `windows_seen` (list of window names) | derived, not stored today | the window folder name where the anchor appears |
| `first_seen_in_window` | derived, not stored today | first of `windows_seen` by `window.json` `started` |
| record-level `publishers` | derived, not stored today | union of `consolidated.json` `edges[].publishers` (stored on each edge today) |
| `article_ids` | derived, not stored today | union of `fragments[].art` (stored on each fragment today) |
| development: member article ids, `first_day`, `last_day` | stored today per window (feed record); its own `id` is not stable | `developments_v0.py` record (`members`, `first_day`, `last_day`) |

### Rows

| # | Change | Exact files and what changes in each | Adds / risks | Waits for the owner's yes | Undo | Check |
|---|---|---|---|---|---|---|
| A | Viewer-only mark | `/workspace/knowledge_pipeline/simulation/wns_viewer_block.js` only. Near L338 (`fresh = cs.filter(c => c.first_seq === last)`) and `wnConceptCard` (L293): on a click of a new "Mark now" button, save `{time, window name, list of concept ids shown}` to browser `localStorage`; "New since your mark" becomes "ids in the feed that are not in the saved list". No other file. | True "new since my last look" for names that match across windows. Per browser; lost if storage is cleared. | Yes: waits for the owner's yes (the viewer page is live). | Revert the one edit in `wns_viewer_block.js`; clear the key in the browser. | Mark on window 101, switch to 102, the list equals a script diff of the two `/api/raw/concepts` feeds (GET). Pass line written before the run. |
| B | Derived concept index from the existing window folders | New script `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t338-seen/build.py`. It reads `/workspace/demo/mockups/structure-live/runs-e2e-*/trace/slow_consolidate/consolidated.json` and `window.json` (read only; `edges[].anchor`, `days`, `publishers`, `fragments[].art`) and writes `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t338-seen/seen-concepts.json` in the shape above. Nothing else changes. Nothing reads the output until A or a later page row is approved. | Gives first/last day, windows seen, publishers and article ids per anchor across the 8 consolidated windows. Windows without `slow_consolidate/` (e.g. 109) are not covered. | The script and file alone are a new file outside live code, so they do not need the live-change yes. Having the viewer read the file waits for the owner's yes (it needs a forwarder line in `/workspace/knowledge_pipeline/.ledger/cp.mjs`, near L366). | Delete `scripts/t338-seen/`. | Run twice: identical sha256. Pick 10 anchors, compare `windows_seen` with the two windows' `consolidated.json` by hand. |
| C | Pass `--prev` to the consolidation | `/workspace/knowledge_pipeline/kit/live/chain_windows.py`, step 3 (consol): add `--prev <previous window>/trace/slow_consolidate/evolved.json` to the command. `slow_consolidate.py:286` already accepts it; it is not edited. | Carries residual node ids and versioned labels (`evolve.py:48`). Not concepts or developments. | Yes: waits for the owner's yes (live pipeline code). | Remove the argument. | Run two saved windows in a scratch folder; the 230-story frozen replay is identical outside the gap. |
| D | Carry development ids across windows | (1) New script `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t338-devprev/save.py`: after a window is built, calls `developments_v0.members_of(build(...))` and writes `/workspace/demo/mockups/structure-live/persist/dev-members-prev.json` ({development id: [article ids]}). (2) `/workspace/knowledge_pipeline/simulation/raw-units.py`, function `developments(src, cut)` (L315-320): it calls `DV.build(td, area, cut)` with no `prev`; change it to read that file and call `DV.build(td, area, cut, prev=<file contents>)`. `developments_v0.py` itself is NOT edited: `build(..., prev=None, ...)` (L333) and `carry_ids` (L306) already exist. (3) The bench must be restarted to load the edit. | Same development keeps one id across windows when at least half of its old members are inside it. Risk: the rule was built for cuts inside one window; untested across days. | Yes: waits for the owner's yes (live code in the bench, and a bench restart is owner-only). | Revert the `raw-units.py` edit, restart the bench, delete `persist/dev-members-prev.json`. | Scratch run on two consecutive windows: count carried ids; read 10 carried and 10 uncarried developments against titles. |
| E | One append-only concept store | Store file: `/workspace/knowledge_pipeline/projects/world-state/runs/persist/concept-store.jsonl` (git-ignored like `runs/sighting/`). Writer: new module `/workspace/knowledge_pipeline/projects/world-state/persist_store.py` (same style as `sighting_store.py`: row key = hash of content, replay writes 0 rows), called from `/workspace/knowledge_pipeline/projects/world-state/slow_consolidate.py` in `main` after the knowledge write (L295). Reader: `/workspace/knowledge_pipeline/simulation/raw-units.py` (new function `since(mark_day)`), exposed by a new GET `/api/raw/since` in `/workspace/knowledge_pipeline/simulation/server.py`, used by `wns_viewer_block.js`. Rows keyed by anchor plus article id, not by edge id (edge ids are unstable). | The only option that survives a rebuild and a bench reset. Largest change: a new live store and four edited live files. | Yes: waits for the owner's yes (live store, live pipeline code, bench restart). | Remove the call in `slow_consolidate.py`, revert the other three edits, move the store file aside. | Replay one past window twice: 0 new rows the second time. Replay windows 101 then 102: new/seen counts equal the diff from row B. |
| F | Not a proposal: listed only to rule it out. Excluded from the change list count (A to E). | none. Reasoning: a reset moves only the graph and its node log; it does not touch the window files that the feeds are built from (`raw-units.py:374`, "the window files are not touched"), so changing the bench adds nothing. | none | Not applicable (not proposed). | none: not proposed | none: not proposed |


### What the viewer-only and derived-file options cannot do

- They cannot make ids stable. They match by concept name or anchor, so a renamed or re-split concept shows as a new one. Development ids still change window to window; row A can only match developments by shared member article ids, which is a re-computation, not a kept id.
- They cannot recover a window that was never consolidated (109 now), or keep history if a window folder is deleted.
- A browser mark is per browser and lost if the reader clears storage.
- They do not make the pipeline remember anything. A reset or rebuild of the pipeline is still invisible to them.

## Recommendation

Do A plus B first, then E if the owner wants a real store. Reasoning: A and B touch no live pipeline code, add the missing piece the page needs (a mark plus a saved snapshot), and settle by measurement whether name-matching is good enough before anyone changes a live store. C and D are small but only help residual nodes and developments. E is the durable answer but is the largest change, so it should wait for A and B to show what shape the rows really need.

The one thing that would prove this wrong: if the B script, run over the consolidated windows, shows that name-matched concepts mostly do not recur from window to window (measured above: 196 of about 1,100-1,400 between 101 and 102, 48 between 102 and 107, mostly `iso:` and `resource:`), then "new since last look" by name would flag almost everything as new, and only a store with stable concept ids (E, with new id rules) would work.

## Could not confirm (UNCONFIRMED)

- What the running bench holds in memory now, and its environment (`G4_DURABLE`, `G4_DURABLE_DIR`): its env showed no matching variables, so I assume defaults.
- Whether the 7-day text deletion has already removed text for the oldest windows (I did not open the newsreader database).
- Why only some windows have `slow_consolidate/` (8 of the run folders listed); I did not check each window's `window.json`.
- Whether `iso:`/`resource:` ids stay stable across a rebuild with new code (I only compared existing windows).
