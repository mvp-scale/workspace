HOLD (loop finished 2026-12-03, ledger D57 L3037): everything left needs the owner. On /go: run session_start.py, report NEEDS YOU, then wait. DONE this run: B2 scored FAIL (L3039); B3 two tries FAIL (L3041, L3043), grouping fix parked as T180; T172 and T174 closed (L3048, L3049); GO.md owner asks written to the ledger as T179; T136 closed (L3064), outside judges moved to T181; T42, T148, T158 reviewed and kept open (L3057-L3059); reader measure V2-B registered (L3065) and scored FAIL (L3066, the first screen shows no more anchors per word than a headline list). OPEN FOR THE OWNER: T179 (six asks incl. the flow reading), T180 (grouping fix a/b/c, recommend b then a), T178 weights (consensus 2-1 hold), T176 R7 wording, T173 crosswalk and MAVEN, T177 which hosted cap governs (D43 vs D12), T148/T42 engine tolerance (L2442), T171/T175 defaults (consensus: 26-row seed PROVISIONAL, country), reader measure choice (T179 ask 5). Do not change the page, 00.1 or the pipeline, and do not arm the loop, until the owner answers. Page stays PROVISIONAL: developments have not beaten a headline list on outside truth at any registered threshold, and the ladder 'PASS' labels (L3031, L3035) are superseded by L3036. Evidence: _remove/knowledge-viz-plan/consensus-digest-2026-12-03.md.

# GO: session handoff

Written 2026-11-26 ~01:30 by a Sonnet 5.5 session at ~70 percent context, at the owner's request ("prepare to transition, easy clear and go"). Previous GO.md: `knowledge_pipeline/GO-history-2026-11-26.md` (older: `GO-history-2026-11-12.md`, `GO-history-2026-11-01.md`). Read this file only.

STANDING: `/clear` then `/go`. Reply in at most 5 plain lines. Model/effort shortcode on every model action (`[S?]` = Sonnet, effort digit unknown, `settings.json` has no `effortLevel`). Evidence rule: no claim without a ledger id, a file with its command, or a run id. Bench :18770 is the owner's; restart only when the owner says. Local files only (`/workspace/_remove/`), no claude.ai artifacts. Announce page changes in words first. No hosted calls, no GPU.

## Goal (owner, 2026-11-25/26)
Clean, lean, polished knowledge consolidation that educates humans extremely fast, across depth and breadth of all news. The Knowledge area must show concepts, sub-concepts and 2-3 further layers with data visualization, not paragraphs. Repeated knowledge is stored and not re-shown; the reader sees what is new and how it relates, and how layers change. "The knowledge flow is off" (owner, last message): the page flow, see "Flow" below. It must be discussed in 00.1 (the owner's file: do not edit without a yes).

## What is done (all uncommitted; D7 commits a95e0ef and 920e746 were the owner's, 11-25 21:46)
Ledger T158: decision D56 L3029 (hide u1, ce1, Across cuts = YES; timed owner read as pass bar = NO); prediction L3030; scores L3031, L3034, L3035, L3036; prediction L3033 (live pile consolidation).
1. **Ladder built** (owner: "no mockup, make it work, two piles"): `knowledge_pipeline/projects/world-state/ladder_v0.py` (IPTC level 1 > Area > developments, +N = articles after the cut, `mixed` flag + `split`), route `/api/raw/ladder` (`simulation/server.py`, `raw-units.py ladder()`), page code `ldDraw()` in `demo/mockups/knowledge-raw/index.html` (shows only when a window has 5+ domains, `LDMIN`; Fiona and Gulf keep their lists), page accepts `?src=trace:<dir>`.
2. **Clean-up (D56):** `dvAcross` call removed, u1 and ce1 `"hidden": true` in `simulation/fixtures/knowledge/areas.json` and skipped in `raw-units.py areas()` (picker = Fiona and Gulf). Code and data stay.
3. **Gates:** `simulation/check-ladder.py` + `check-ladder-page.js` (new, 15 bars). `simulation/check-raw-complete.py` taught ladder mode and the 5 Across-cuts assertions replaced by 1: RESULT PASS (L3035). `check-developments --area c1,mix` 19 of 19.
4. **Two piles, same code, final: check-ladder 15 of 15 on both.** Historical = `runs-e2e-101` (464 articles, 96 developments + 43 thin, 52 mixed, first screen 276 words, top-10 domains 92%). Live = `runs-e2e-102` (built 11-26 from the last 10 h of the queue: 904 articles, 147 + 112 thin, 85 mixed, 299 words, 88%; slow clock partial 761/904; its first consolidation hit the 421 s cap, re-run alone took 10.5 min).
5. **Independent verifier (Sonnet):** `_remove/knowledge-viz-plan/verify-ladder.md`. Found and I fixed: silent tie-break placement, my joint-majority bug, tautological bars, stray-day count. Still true: Area is a cross-tab, not a strict child of the domain (36-38% of articles disagree); +N rests on a default cut (last 25%), not a stored last look; 60 percent of developments are "mixed"; domain labels are fair at article level (46 of 60 sampled) but weak at development level.
6. **Design work (local, `_remove/knowledge-viz-plan/`):** `plan.html` (plan page, rendered), expert notes A, B, C, researcher notes R1-R3, Opus draft of a new 00.1 section `00.1-section-draft.md` (v2; v1 kept) with two audits `audit-1-evidence.md`, `audit-2-words-and-fit.md`. 00.1 itself is untouched.
7. **Bench :18770** restarted by the agent at the owner's request, now PID 2912166, new code. "Pipeline window" source shows runs-e2e-101; the live pile is only reachable with `?src=trace:/workspace/demo/mockups/structure-live/runs-e2e-102`. My throwaway servers (18771, 18772, 18773) are stopped.

View the ladder: http://localhost:8100/mockups/knowledge-raw/index.html?src=trace:/workspace/demo/mockups/structure-live/runs-e2e-101 (or -102), click Next until 7 steps are lit, click step 5 Knowledge, tab Developments.

## Honest limits (say them, do not hide them)
- All bars are written by us: they show the page is exact, short and consistent, not that a reader learns faster. Speed and retention are unmeasured. The owner declined a timed read and bans human raters; outside-truth options are in `00.1-section-draft.md` section 4.
- The development card shown when one is opened is still the old prose card (389-959 words). Not redone.
- Compression by the 10:1 bar is about 1.0:1; stored foundation across windows does not exist; sub-concept cannot be derived as a hierarchy today.
- Timings (bench): concepts 4.6 s and 3.7 MB, developments 1.4-2.4 s, ladder 1.5 s (recomputes developments inside), knowledge feed 9.5 MB. Nothing is cached.

## Flow (the owner's last concern; proposal only, nothing changed)
Today: Story page is article-centric; click Next, wait for 7 steps, click step 5, then 4 tabs (Developments, Concepts, Build, Evidence). Knowledge is window-level but only fills as articles are replayed. Proposal: (1) land on the ladder; (2) one stage strip with the compaction counts (articles > evidence > assertions > reinforced > developments) under the seven stage names; (3) drill-down (domain > Area > development > assertion > evidence, path line) replaces the tabs; (4) the per-article journey becomes a drill-through from any evidence row; (5) demote Concepts until a sub-concept tree exists. Ask the owner which "flow" they mean (page navigation, or the flow between the stages) before changing anything.

## Owner asks (no step starts before the answer; batch them in one message, open-ended)
1. **Flow redesign:** which flow is "off", and may the next session start with points 1 and 2 as a before-and-after screenshot pair for approval?
2. **Layer mapping** (decision 1): their names (semantic / knowledge-relations / evidence) against 00 section 8 (observation / assertion / ontology concept); three neutral options in the 00.1 draft section 6.
3. **00.1 edits** (decision 6): may a dated section be added (the draft is `_remove/knowledge-viz-plan/00.1-section-draft.md`) and retired words replaced?
4. **Decision 3** leftovers: recommendation park B2, park C2, score F. **Decision 7:** KIT interview or goal templates (recommend templates).
5. **Sub-concept source** (Subarea, Capability, IPTC level 2, developments under their Area, or keep the gap line) and the **outside-truth option** for "learns faster" (untimed PNG look / Wikipedia questions answered by local Clef / ship PROVISIONAL).
6. Small, unapproved: cache the developments result per window (would take the Developments tab from ~3 s to ~1.5 s, no output change); hide or lazy-load the Concepts tab; commit the uncommitted files (index.html, raw-units.py, server.py, areas.json, check-raw-complete.py, ladder_v0.py, check-ladder.py, check-ladder-page.js).
7. Older NEEDS YOU lines T171-T178 are separate; `session_start.py` prints them.

## Next (after answers; in this order, each with a ledger prediction first, announce first, render at 1300 and 390 and look)
a. Flow points 1-2 as screenshots in `_remove/` for approval (no live change). b. Trim ladder row text so the first screen has margin under 300 words (live pile is at 299). c. Per-window cache for developments/ladder. d. Redo the development card with the E1-E12 rules (`playbook/design/presentation-process/type-encoding-rules.md`); expert A's sketch is in `expert-A-visual-encoding.md` section 3. e. Round 3 Placement from the 00.1 draft (area and domain on each development record). f. Live piles need a bigger consolidation budget: 900 articles used 2379 s slow of a 3600 s window.

## Commands
```
PY=/workspace/models/embed-zs/.venv/bin/python ; KP=/workspace/knowledge_pipeline
# own sim server + own frontend (never touch :18770 without the owner); stop by verified PID
cd $KP && SIM_PORT=18771 KR_AREA_FREEZE=1 nohup $PY simulation/server.py > /tmp/sim18771.log 2>&1 &     # ~1-4 min to listen
cd $KP/simulation && $PY check-ladder.py --sim http://127.0.0.1:18771 --src trace:<window dir> [--page http://127.0.0.1:18773/mockups/knowledge-raw/index.html --shots <dir>]
#  page frontend for check-ladder --page: a 25-line proxy was used (scratchpad front.py, gone); check-raw-complete.py has the same built in: --sim ... --port 18772 --shots <dir>
cd $KP && KR_AREA_FREEZE=1 $PY simulation/check-developments.py --area c1,mix
cd $KP/.ledger && node cp.mjs note T158 "[S?] ..." --who "S?"      # decisions: node cp.mjs decision D57 "<text>" --who "S?" --evidence file:<path>
```
Ledger syntax learned: `decision <Dn> "text" --who ... --evidence file:...`; `note <task> "text" --who`.

## Standing rules that bit this session
Announce page changes first (11-24 drift); words from `playbook/design/terminology.md` only, new words marked NEW; no human raters; render and look before showing; kill by verified PID; one-hour cap on unattended jobs (chain_windows has a 60 min hard cap); do not commit unless the owner asks; Opus/Fable only on the owner's ask (the owner asked for Opus + Sonnet team on 11-25).
