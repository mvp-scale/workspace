# T346 Exact change spec for plan rows A and B (T338 plan)

Spec only. Nothing below has been applied. Rows C, D and E of the T338 plan stay as listed options and are not specified here. Written 2026-12-15.

Short names used below. BLOCK = `/workspace/knowledge_pipeline/simulation/wns_viewer_block.js` (448 lines, first line `/*WNS-START*/`, last `/*WNS-END*/`). VIEWER = `/workspace/knowledge_pipeline/.ledger/viewer.html`. The same block sits in VIEWER between `/*WNS-START*/` (VIEWER:859) and `/*WNS-END*/` (VIEWER:1306). Line N of BLOCK is line N + 858 of VIEWER. I checked this with `diff` of the two ranges: the only difference is line 3, the `WNS` data line that `/workspace/knowledge_pipeline/simulation/world_news_original_build.py:38-39` rewrites. Nothing else copies BLOCK into VIEWER (grep over .py, .mjs, .sh, .md found only that builder and the plan files), so every BLOCK edit is made by hand a second time in VIEWER, and the check at the end of each option proves the two still match.

"Page change" = the viewer page the owner looks at: announce to the owner first, then wait for the yes. "Ledger-tool change" = `cp.mjs`, which runs the viewer server on :18766. "Derived file only" = a new file nobody live reads. None of the changes touch `projects/`, `kit/` or the bench :18770. Line numbers are today's lines, before any edit in this spec is applied. Within one file, apply edits from the bottom up so earlier line numbers stay true.

Windows live at `/workspace/demo/mockups/structure-live/runs-e2e-N/` where N is the number (N = 1, 2, 3, 4, 5, 101, 102, 107 have a consolidation today; 109 does not).

## Honest limit of A on its own

`WN_SRC` (BLOCK:12) offers three sources: `area:c1`, `area:mix`, `queue`. The two `area:` sources are fixed saved windows, so their concept list never changes, and `queue` has no concept feed. A mark on them would always say "None". So A includes change A1, which adds a source that does change: the newest window. That source only has a map once the newest window is consolidated (window 109 is not; `GET :18770/api/raw/window?src=window` reported `consolidated:false`). Until then the card says "There is no concepts feed for this window" (BLOCK:299). I did not run the page with this source (UNCONFIRMED).

## Option A: saved reader mark in the viewer (page change, viewer file only)

Storage key: `wns.mark.v1` in the browser's `localStorage`. One key, one JSON object, one entry per source.

JSON shape, real example values (source `area:c1`, window `area-c1`, 43 concepts in `GET :18770/api/raw/concepts?src=area:c1`, first ids as returned):

```
{"v":1,"sources":{"area:c1":{"saved":"2026-12-15T21:00:00.000Z","window":"area-c1","ids":["person:fiona","iso:US","facility:cincinnati zoo","..."]}}}
```

`ids` is the full list of 43 `concepts[].id` of that feed; the `...` stands for the other 40 and is written by the code, not typed. `saved` is the click time in `toISOString()` form. `window` is `v.cn.source.name` (value `area-c1`, from the same GET).

Who writes it: the page, only when the reader clicks the new button "Mark now". When: on that click, once, replacing that source's entry. Nothing else writes it.

How "new since your mark" is computed (step by step, replaces the test at BLOCK:332):
1. `mark = wnMarkGet(WN.src)`: read `localStorage['wns.mark.v1']`, parse, return `sources[WN.src]` or `null` (also `null` on any parse error).
2. If `mark` is `null`: keep today's rule `cs.filter((c) => c.first_seq === last)` and today's sentence "This page has no reader mark yet ...". Nothing changes for a reader who never clicks.
3. Else `seen = new Set(mark.ids)` and `fresh = cs.filter((c) => !seen.has(c.id))`.
4. The sentence under the heading becomes: `Your mark was saved ${mark.saved.slice(0, 10)} on window ${mark.window}; this lists the ${fresh.length} of ${cs.length} concepts now in the map that were not in it.`
5. "Mark now" calls `wnMarkSet(WN.src, {saved, window, ids})` with the current `cs` and re-renders the card by calling `wnConceptCard(v)` again and replacing `#wn-cmapcard`.

### Changes (BLOCK, then the same edit in VIEWER)

| # | File and lines | Current text (fragment) | New behaviour | Kind | Undo | Check | Waits for the owner's yes |
|---|---|---|---|---|---|---|---|
| A1 | BLOCK:12, VIEWER:870 | `const WN_SRC = [['area:c1', 'Fiona the hippo'], ['area:mix', ...], ['queue', 'Live news']];` | Add a fourth entry `['window', 'Newest window']` before `['queue', 'Live news']`. The bench already accepts `src=window` (`/workspace/knowledge_pipeline/simulation/server.py:268` comment lists `window`). | Page change | Delete the entry | Pick "Newest window" on the page: the Knowledge stage shows a map or the sentence at BLOCK:299 (UNCONFIRMED which until the page is opened) | Yes |
| A2 | Insert after BLOCK:296 (the `const WN_RES = ...` line) and before BLOCK:297, VIEWER after 1154 | BLOCK:297 is `function wnConceptCard(v) {`; BLOCK:296 starts `const WN_RES = {"resource:asset_wealth"` | Add two one-line functions. `wnMarkGet(src)`: `try { return (JSON.parse(localStorage.getItem('wns.mark.v1')) \|\| {}).sources?.[src] \|\| null; } catch (e) { return null; }`. `wnMarkSet(src, m)`: reads the whole object (or `{v:1,sources:{}}`), sets `sources[src] = m`, writes it back with `localStorage.setItem('wns.mark.v1', JSON.stringify(o))`, in a try so a full or blocked store does not break the page. | Page change | Delete the two lines | In the browser console: `wnMarkSet('area:c1', {saved:'x', window:'w', ids:['a']})` then `wnMarkGet('area:c1')` returns the same object | Yes |
| A3 | BLOCK:332, VIEWER:1190 | `const fresh = cs.filter((c) => c.first_seq === last), freshB = fresh.map((c) => h('button', ...` | Replace `const fresh = cs.filter((c) => c.first_seq === last)` by `const mark = wnMarkGet(WN.src), seenIds = mark ? new Set(mark.ids) : null, fresh = seenIds ? cs.filter((c) => !seenIds.has(c.id)) : cs.filter((c) => c.first_seq === last)`. The rest of the line (`freshB = ...`) is unchanged. | Page change | Put the old text back | With no key saved the list equals the old list (same count as before the edit); after "Mark now" the count is 0; after switching to a feed with a different id list the count equals a script diff of the two `concepts[].id` lists | Yes |
| A4 | BLOCK:338, VIEWER:1196 | `text: \`New since your mark (${fresh.length})\`` and `text: \`This page has no reader mark yet, so this lists concepts first seen in the latest article (article ${last + 1} of ${last + 1}).\`` | (a) Make the second text conditional: when `mark` is set use the sentence in step 4 above, else keep the old text. (b) Add one button as the first child after the heading: `h('button', { class: 'tag', 'data-wn': 'mark-now', style: 'border:0;cursor:pointer', onclick: () => { wnMarkSet(WN.src, { saved: new Date().toISOString(), window: (v.cn.source \|\| {}).name \|\| WN.src, ids: cs.map((c) => c.id) }); const old = document.getElementById('wn-cmapcard'); if (old) old.replaceWith(wnConceptCard(v)); }, text: 'Mark now' })`. | Page change | Put the old text back | Click "Mark now": heading reads "(0)", sentence shows today's date and window name, and `localStorage.getItem('wns.mark.v1')` holds the JSON shape above. Reload: the same count survives (it did not before). | Yes |

Check for the whole option (run after A1 to A4 in both files): `sed -n '/WNS-START/,/WNS-END/p' /workspace/knowledge_pipeline/.ledger/viewer.html | diff /workspace/knowledge_pipeline/simulation/wns_viewer_block.js -` must show exactly one differing line, line 3 (the WNS data line). Viewer reload needs no restart: VIEWER is read from disk on every request (`cp.mjs:386` `res.end(readFileSync(page))`).

Undo for the option: revert the four edits in both files (`git checkout` of the two files is not offered here because both have uncommitted work in the tree; undo by hand from the quoted current text) and remove the key with `localStorage.removeItem('wns.mark.v1')`.

What A cannot do: the mark is per browser and per source; it cannot say when a concept was first seen, only that it was not in the saved list; it matches by concept id, so a concept whose id changes between windows shows as new (ids from names match; see option B).

## Option B: derived seen-concepts file, read by the viewer

### B script and files

New script (does not exist yet): `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/build.py`. New output (does not exist yet): `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/seen-concepts.json`. Run by hand: `python3 /workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/build.py`. Python standard library only, CPU, no model, no network.

Inputs (read only):
- Glob `/workspace/demo/mockups/structure-live/runs-e2e-*/trace/slow_consolidate/consolidated.json`. Today 8 files match: runs-e2e-1, -2, -3, -4, -5, -101, -102, -107.
- Next to each, `/workspace/demo/mockups/structure-live/runs-e2e-101/window.json` (and the same file name in each other window folder), field `started` (e.g. `2026-11-22T07:24:24Z` for runs-e2e-101). runs-e2e-107 has no `window.json`, so its `started` is `null`; windows with `null` sort after dated ones, by folder name.
- Fields read from each `consolidated.json` `edges[]` entry (12,061 edges in runs-e2e-101, all with `days`): `anchor`, `subj`, `obj`, `days`, `publishers`, `fragments[].art`.

Method: for every edge, each of the three names `anchor`, `subj`, `obj` that is non-empty is a concept id; the edge's `days`, `publishers` and fragment article ids are added to that id's record, and the window name is added to its `windows_seen`. Day values are the articles' published dates, not the days the pipeline read them (the `days` of the first edge of runs-e2e-101 is `["2026-11-22"]`).

Output JSON shape, with a real record computed from those 8 files (concept id `concept:forecast`):

```
{"v":1,"built_from":["runs-e2e-1","runs-e2e-101","runs-e2e-102","runs-e2e-107","runs-e2e-2","runs-e2e-3","runs-e2e-4","runs-e2e-5"],
 "concepts":{"concept:forecast":{"first_seen_day":"2026-11-22","last_seen_day":"2026-11-25","windows_seen":["runs-e2e-101","runs-e2e-102"],"first_seen_in_window":"runs-e2e-101","edges":3,"publishers":["BBC World","MassLive","Times of India"],"article_ids":["76f9f5455916395883b386f0c79e4a42583a1ddeb31a16719f1cd44b1e206099","799e83ecef26125cfc6a47ca9a5c0720c3ae528cca1e5ed71a7bd24c8371c9c8","e78f8cca5a42f99345b33033a8fc0b6cdcbc7733ee4e64fc256ca80ae8008160"]}}}
```

`edges` = count of edges naming the id (1 in runs-e2e-101, 2 in runs-e2e-102). Every field except `edges` and `first_seen_in_window` is derived, not stored today, from the sources named above; `first_seen_in_window` = the first entry of `windows_seen` after ordering by `started`. The file is sorted and has no clock inside, so two runs give the same bytes.

How concept ids are matched across windows: by the name string (`iso:US`, `person:fiona`, `concept:forecast`), exact match. What is lost: (1) a concept the viewer shows that never appears in any edge is missing: for runs-e2e-101, 981 of the 1,065 ids in `GET :18770/api/raw/concepts?src=trace:runs-e2e-101/trace` appear as an edge `anchor`, `subj` or `obj`, so 84 do not (examples: `event:great`, `facility:area`); (2) a renamed or re-split concept looks new; (3) windows without a consolidation (109) are absent; (4) `iso:US` shows `first_seen_day` `2025-05-20` because article published dates can be old, so "first seen" means first published, not first read.

### Changes

| # | File and lines | Current text (fragment) | New behaviour | Kind | Undo | Check | Waits for the owner's yes |
|---|---|---|---|---|---|---|---|
| B1 | New file `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/build.py` | does not exist | Implements the method above and writes B2 | Derived file only | Delete the folder `t346-seen/` | Run twice: same sha256 of the output; for 10 chosen ids, `windows_seen` equals the list of windows whose `consolidated.json` names the id (grep) | Not needed for writing the script and its output (new files outside live code); needed before anything live reads it. Listed: waits for the owner's yes for B3 to B5 |
| B2 | New file `/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/seen-concepts.json` | does not exist | Output of B1 in the shape above | Derived file only | Delete the file | `python3 -c "import json;print(len(json.load(open(PATH))['concepts']))"` prints a count; the record for `concept:forecast` equals the example above | As B1 |
| B3 | `/workspace/knowledge_pipeline/.ledger/cp.mjs`, insert after line 380 (the `}` that ends the `/training` route begun at line 377 `if (path.endsWith('/training')) {`), before line 381 `if (path.endsWith('/data')) {` | the `/sim/` route (lines 366-372) forwards only to `http://127.0.0.1:8100/sim-api/raw/` plus a plain name, never to a file | Add a route: `if (path.endsWith('/seen-concepts')) { try { res.writeHead(200, { 'content-type': 'application/json', 'cache-control': 'no-store' }); return res.end(readFileSync('/workspace/knowledge_pipeline/integration-2026-12-05/scripts/t346-seen/seen-concepts.json')); } catch (e) { res.writeHead(404, { 'content-type': 'application/json' }); return res.end('{"error":"no seen-concepts.json; run build.py"}'); } }`. GET only (the server already refuses other methods at line 364). | Ledger-tool change (viewer server) | Delete the inserted block; restart the viewer | After the viewer restart: `curl -s localhost:18766/seen-concepts` returns the file; before B2 exists it returns the 404 JSON | Yes, and the restart of the viewer :18766 is the owner's (the running server holds the old route table) |
| B4 | BLOCK:227, VIEWER:1085 (`wnKnow`) | `const [k, d, cn] = await Promise.all([wnApi('knowledge?src=' + encodeURIComponent(key)), wnApi('developments?src=' + ...), wnApi('concepts?src=' + encodeURIComponent(key)).catch(() => null)]); WN.kn[key] = { k: k.knowledge, d, art: k.articles \|\| {}, cn };` | Add a fourth item to the array: `fetch('./seen-concepts', { cache: 'no-store' }).then((r) => (r.ok ? r.json() : null)).catch(() => null)`, destructure it as `sn`, and store `seen: sn` in the object after `cn`. A missing file leaves `seen` null and the page works as before. | Page change | Remove the added item and field | `WN.kn['area:c1'].seen` in the console is the file content (or `null` if B2 is absent); the page loads unchanged when it is `null` | Yes |
| B5 | BLOCK:332 and BLOCK:338, VIEWER:1190 and VIEWER:1196 (apply on top of A3 and A4) | BLOCK:332 `freshB = fresh.map((c) => h('button', { class: 'tag', style: 'border:0;cursor:pointer', 'data-wn': 'cn-' + c.id, onclick: () => open(c), text: c.label }));` | In that `h('button', ...)` add `title:` set to `(v.seen && v.seen.concepts[c.id]) ? \`first seen ${v.seen.concepts[c.id].first_seen_day}, in ${v.seen.concepts[c.id].windows_seen.length} window(s), ${v.seen.concepts[c.id].publishers.length} publisher(s)\` : 'not in the seen-concepts file'`. In the BLOCK:338 sentence (when `mark` is set) append ` ${fresh.filter((c) => v.seen && v.seen.concepts[c.id] && v.seen.concepts[c.id].first_seen_day > mark.saved.slice(0, 10)).length} of them were first published after the mark day.` | Page change | Remove the added `title` and the appended clause | Hover a tile in the list: tooltip shows the day and counts of the example record (for `concept:forecast`: `first seen 2026-11-22, in 2 window(s), 3 publisher(s)`); with `seen` null the tooltip says `not in the seen-concepts file` | Yes |

Check for the whole option: the same `diff` of the BLOCK and VIEWER ranges as in option A (one differing line, line 3); `curl -s localhost:18766/seen-concepts | python3 -c "import sys,json;print(len(json.load(sys.stdin)['concepts']))"` equals the count from B2.

Undo for the option: remove B3 to B5 by hand (and restart the viewer for B3); delete the `t346-seen/` folder for B1 and B2.

What B cannot do: it covers only windows that have a `consolidated.json`; it does not run itself (someone must run `build.py` after each new consolidation); it reads past window files, so it is a cache of them, not a store that survives deleting them; it matches by name only.

## Counts

Option A: 4 changes (A1 to A4). Option B: 5 changes (B1 to B5). Rows C, D, E: not specified.
