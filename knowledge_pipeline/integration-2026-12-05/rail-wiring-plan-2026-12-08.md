# Rail wiring plan (2026-12-08): put the redesigned pages into the real viewer

Planner [O?]: the session runs on Opus (named in the system prompt). `effortLevel` is not set in `/root/.claude/settings.json`, so the effort digit is unknown. This plan is read-only. Nothing was run except reads, `curl -s localhost:18766/data` and `/ops` (local), and the counts shown with their commands. Owner words: L3906 ("correct the rest of the left-hand navigation bars ... we are stuck"), L3899 ("we need a gap check ... I can't accept it you just saying that it's done. You need evidence"), L3892 (Engine v4: "I'll accept it ... let's just move forward").

Terms used below:
- **Rail**: the left list of tab buttons, `VIEWS` at `.ledger/viewer.html:210`. There are 9 tabs: Story, Engine, Live, Map, Work, Training, Quality, Rules, World news (the `ops` key).
- **Dispatch**: the object at `viewer.html:912` that maps each tab key to its function.
- **Mock**: a static page built by a script from live data. It is not wired. The v4 mocks are in `demo/mockups/viewer-redesign/v4/`; Live and World news are v3 only.
- **Wire**: re-write a tab's function in `viewer.html` with the viewer's own `h()` helper (`:195`, which sets text only through `textContent`) so that it shows what the mock shows.
- **Old record fold**: the tab's old function, renamed and rendered inside one closed `<details>`. T219 did this for Training (`trainingView` `:497` wraps `trainingView0` `:502`).
- **LOST**: an old string that has no new home and no recorded retirement (`v4/gap-check-final.md`).

## A. Bottom line

| | |
|---|---|
| Order | Step 0: shared parts (helpers pulled from `story()`). Then Engine, Live, World news, Quality, Map, Work, Training, Rules. This is the brief's order (`tabs-redesign-brief-2026-12-08.md` section 9.1) and the owner's priority (L3819: "engine live, the other ones are"). |
| Size | About 40 to 120 new lines per tab, plus about 3 lines for each old-record fold (my estimate; see table B). One tab per local commit. |
| Done | Story was rebuilt (T223, commit e713ae3). Quality has honesty labels (B1, commit 909a234). Training's old rows are folded (T219). All 8 mocks and the gap check exist (T228, L3902). |
| Blocks | Nothing blocks starting the work. Three things block parts of it. (1) The Engine "window 104 vs 105" tile reads `run.json` from disk, and no route serves those fields. (2) The 41 LOST items block deleting any old fold. They do not block wiring, because the fold keeps the old strings on the page. (3) Owner answers to T224 and T225 (L3809, L3810) block Connect, Knowledge and Decision numbers. They do not block the wiring. |
| First step today | Step 0, shared parts: one Sonnet [S3] builder edits `viewer.html` only. Pass line: Story renders the same before and after (1300 px screenshot diff) and `grep -c innerHTML viewer.html` stays 0. |

## B. Per-tab table

Line numbers are from `grep -n "^function " viewer.html` (939 lines today). Viewer lines are long, so the line counts below are rough sizes (my estimate, compared with the build script's length).

| Tab | Real viewer now | Mock to wire from | Functions to change (line) | Old record as closed fold? | Gap-check pass line | Owner look? | Est. new lines |
|---|---|---|---|---|---|---|---|
| (step 0) shared | Story's row, chip, gap line and folds are built inline in `story()` | `story()` itself | `story` :394, new top-level helpers (`stageRow`, `chip`, `gapLine`, `olderFold`). Move `TERMS` out of `engineView` (:647) into one shared glossary | n/a | Story literals before = after (same 27 strings); screenshot unchanged | no | 40 to 60 |
| Engine | Old Engine card (Clef-era fields, fitness, glossary) | `v4/engine.html` (`build_engine.py`, 157 lines) | `engineView` :606 → `engineOld`; new `engineView`; dispatch :912; `sub.engine` :909 | Yes: "Older Engine record, 2026-11-12 (reference only)", rendered whole | All 27 Engine LOST present (inside the fold); 0 new LOST; the glossary terms reachable from the front | Accepted (L3892). Show the render only | 80 to 120 |
| Live | `liveView` :321, `runTable` :281, `runningStrip` :307, `fetchHist` :313 | `v3/live.html` (static, no build script) | `liveView` → `liveOld`; new `liveView`; keep `runTable` | Yes | 3 Live LOST kept: "No finished runs match." and "+N more, see All runs" stay as live states in the new function | Yes: v3 had no owner "accept" line | 30 to 50 |
| World news | `opsView` :473 (window, steps, health from `/ops`) | `v3/world-news.html` (static) | `opsView` → `opsOld`; new `opsView` | Yes | Both LOST kept as live states ("Loading operations data.", "/ops route did not answer") | Yes | 40 to 60 |
| Quality | `quality` :786, `gateSheet` :857, B1 labels | `v4/quality.html` (`build_quality.py`, 56 lines) | `quality` → `qualityOld`; new `quality`; `gateSheet` unchanged | Yes | 7 Quality LOST present ("Going in", "Coming out", "applies to", legend words); 49 of 49 gates shown | Show the render | 30 to 45 |
| Map | `mapView` :429, `capSheet` :843, `stageSheet` :852 | `v4/map.html` (`build_map.py`, 108 lines) | `mapView` → `mapOld`; new `mapView` | Yes | 0 LOST today; every task square in a stage row or in an "unplaced" row | Show the render | 50 to 70 |
| Work | `work` :446, subtitle edited (bde6c34) | `v4/work.html` (`build_work.py`, 127 lines) | `work` → `workOld`; new `work`; per-task detail goes to the existing `taskSheet` :828 | Yes | 0 LOST today; the 229 `<details>` in the mock (`grep -o '<details' work.html \| wc -l`) become 0 inline folds: each task opens the side sheet | Show the render | 50 to 70 |
| Training | `trainingView` :497 (note + fold), `trainingView0` :502 | `v4/training.html` (`build_training.py`, 198 lines) | `trainingView` rewritten; `trainingView0` stays in its fold | Already folded (T219) | 1 LOST ("Loading training data.") kept as a live state; 23 mock `<details>` cut to one open at a time | Show the render | 80 to 120 |
| Rules | `rules` :587, `ruleSheet` :868 | `v4/rules.html` (`build_rules.py`, 95 lines) | `rules` → `rulesOld`; new `rules` | Yes | 1 LOST ("North star"): starSheet is reachable only from Story (:911); keep it there and link to it | Show the render | 40 to 60 |

Story is out of scope (already rebuilt). One finding: `storyOld` (:352) is defined but never called (`grep -n storyOld viewer.html` returns only its definition). So Story did not follow the T219 fold pattern, and its 22 old strings (counted in `gap-method-plan` section B.1) are not on any page. That is G question 4.

## C. How to wire safely (every tab, same steps)

1. **Ledger first.** `cd .ledger && node cp.mjs` start the tab's task with `--who S?`. B1 shows why the flag matters: its done was refused for a holder mismatch, L3747. Then write a PREDICTION note with that tab's pass line from table B. The bar never moves after the result.
2. **Rename, do not delete.** `fooView` becomes `fooOld`. The new function ends with `olderFold('Older <tab> record (reference only)', fooOld())`: a closed `<details>` whose summary carries a count, as T219 does at :497-500.
3. **Rebuild with `h()`, never with `innerHTML`.** Today `grep -c innerHTML viewer.html` = 0, and it must stay 0. The mock HTML is a picture, not a source. Each tile reads the same field the build script's number-to-source table names (each `build_*.py` prints it through `S(n, source)`). The viewer already holds `D` (`/data`), `OPS` (`/ops`, :472) and `TR` (`/training`, :496). No number is typed into the page.
4. **One fold open at a time.** Give every fold on a tab the same `name` attribute (`h('details', { name: '<tab>' })`; Chrome supports exclusive `<details>` groups). Per-item detail goes to the side sheet (`open()` :252), not into nested folds.
5. **Page job first.** The subtitle in `sub` (:909) states the tab's one job (from `tabs-redesign-brief`). Then Stage 1 FOCUS (named tiles), then Stage 2 INVITE (one hook). The Health line and the alarm strip stay in the shell (:912) only. Their text is not repeated inside a tab.
6. **Gap check against the REAL viewer.** Run a copy of `v4/gap_check.py` with two changes. OLD inventory = literals of the old function at the pre-edit git revision, read by the call-graph walk from `gap-method-plan` B.1-B.4 so that wrappers and sheets are included. NEW place = the served page text with every fold opened (headless Chrome dump of `localhost:18766/#<tab>`). The new inventory source for the old content is the old function kept in the fold. Pass: LOST = 0 against that tab's pre-edit inventory, and the count on the front (outside the fold) is reported apart.
7. **Render check.** Headless Chrome at 1300 px and 390 px, before and after, with both looked at (memory: render before showing). The Chrome plugin is used only to show the owner (L3906), never as the check itself.
8. **Blind number check.** A Haiku [H2] gets only the screenshot text and the raw `/data`, `/ops` and `/training` JSON. It confirms each tile number: YES, NO or UNSURE. Then `tools/mm3local` (local Clef) runs on the same yes/no list. Pass: at least 90 percent of decided claims agree, and no NO stays open. Splits are recorded.
9. **Score, commit, next.** Write a SCORE note with the commit id, the files and the MM3 run id. Commit `viewer.html` alone, locally, with an explicit `git add`. Never push. The undo is `git checkout <rev> -- knowledge_pipeline/.ledger/viewer.html`. `cp.mjs` reads `viewer.html` on every request (`cp.mjs:336`), so no restart is needed.

## D. Blockers (from files and the ledger)

| # | Blocker | Source | What unblocks it | Who | Wiring proceeds without it? |
|---|---|---|---|---|---|
| 1 | T224: approve one full-chain window run (`chain_windows.py`, 30 min) | L3809 | A yes or no | Owner | Yes. Connect and Knowledge rows show "not measured" until a window runs |
| 2 | T225: the decider records source pointers (live code change) | L3810 | A yes or no; L3907 recommends yes after T224, with replay Q36 as the pass line | Owner | Yes. The Decision row shows "0 of 98 answers trace to source" |
| 3 | Engine tile "window 104 vs 105": `build_engine.py:8` reads `runs-e2e-104/105/trace/run.json` from disk. `/ops` serves only the latest window's `stages` and per-window summary rows (keys: `built, window, stages, history, by_version, health`), with no `code_hash` or `model_sha` | `build_engine.py:25-31`, `cp.mjs:279-291` | Add `code_hash`, `model_sha` and `stages` to each `history` row in `opsData`, then restart :18766 by verified PID. This is a `cp.mjs` change, which the gap plan lists as owner-gated | Owner yes, then Sonnet | Yes. The tile shows "not served yet" |
| 4 | 41 LOST items (Engine 27, Quality 7, Live 3, World news 2, Training 1, Rules 1) | `v4/gap-verdicts-all.json` (Counter by tab and verdict) | Each needs a home, or an owner line that retires it | Owner (batch yes/no) | Yes. The old-record folds keep all 41 on the page. They block only deleting a fold later |
| 5 | No shared glossary: 18 of the 27 Engine LOST items cite the missing glossary. The other 9 cite the Engine fold, which holds only names (my count of the reasons in `gap-check-final.md`) | brief section 0 | Step 0 moves `TERMS` (:647) to top level | Sonnet | Yes |
| 6 | "v6b-student is the challenger" (`truthStrip` :349, Story fold only) contradicts the data: `/data` `engine.card` = "BitMob Expert 1 v6b-student", and `training.json` says "v6b-student already live" | `curl /data`, `grep v6b-student training/training.json` | Mark the old literal stale in its fold, or retire it with an owner line | Owner yes/no | Yes. It is not on any tab being wired |
| 7 | Live and World news mocks are static (no build script, no number sources) | `ls v3/` | The builder writes the number-source table while wiring from `D.live` and `OPS` | Sonnet | Yes. These two need an owner look |
| 8 | Live and World news depend on window data. The latest window is 105 with 78 items, which `/ops` marks `small` | L3794, `/ops` `window.small` | Run more windows (T224) | Owner | Yes. The header says "small window" |
| 9 | Commit and push rules: CLAUDE.md lists commit, push and publish as owner-only | `/workspace/CLAUDE.md` | Recent practice is a local commit per step, not pushed (`git log`: "Not pushed.") | Owner (G question 1) | Yes, if the answer is yes |
| 10 | Contract release (v2.1) | gap-method-plan, owner gates | Owner release | Owner | Yes. The pages show `D.contract` as it is |
| 11 | Held tasks T153, T154, T155 (P4 inputs, P5 across articles, P6 ontology) | L2549-L2551: wait on the MN-DS yes, a download and a promotion rule | Owner answers | Owner | Yes. They are not page work. Map shows them as Waiting |

## E. Work already toward this ("is there work towards that?")

In progress today (`curl -s localhost:18766/data`, `status == in_progress`):

| Task | Is it this work? | State and evidence | Action |
|---|---|---|---|
| B1 Quality honesty | Yes (Quality) | Done in substance: commit 909a234; all four pass lines held (L3746) | Cannot be marked done because of a holder mismatch (L3747). Close it with a note under the Quality wiring task, or done by the original holder |
| T220 Live window rows and World news | Yes (Live, World news) | Step 1 passed (L3794). Step 2, window rows on Live, is still open | Fold step 2 into the Live wiring step and close T220 when Live's pass line holds |
| T223 Story rebuild | The precedent | Built (e713ae3, L3818). The prediction L3808 has no score line | Score L3808 against a render now, then close. Also settle `storyOld` (B finding) |
| T227 Crosswalk and training method | Partly (feeds Training) | Blind score 95.6 percent (L3836). Its acceptance needs "owner says correct" | Stuck on owner words only |
| T228 Page jobs, focus then invite | Yes: the design source | Mocks and gap check done (L3902). Acceptance needs "owner says correct" | Stuck on owner words. The wiring tasks below carry it forward |
| T230 Ledger merge plan | No (ledger, not pages) | Plan scored as a note (L3905) | Separate track |

Nothing is stuck on a machine: L3907 records that no job was running. The stall is (a) no wiring task is open, and (b) the owner answers T224, T225, T227 and T228 are pending.

## F. Order and cost

The next free id is T231: the highest task in `/data` is T230, and `grep -c '"T23[1-9]"' ledger.jsonl` = 0. The gap-method plan proposed T231 to T236 for its gap kit, but did not open them. `cp.mjs` assigns ids, so check again when opening. The ids below assume wiring opens first. If the gap kit opens first, shift them.

| Phase | Task | Work | Agents | Unattended cap |
|---|---|---|---|---|
| 0 | T231 | Shared parts, glossary, fold helper | 1 Sonnet [S3] builder; 1 Haiku [H2] check | 40 min |
| 1 | T232 | Engine (old card in fold; 104 vs 105 tile "not served" until blocker 3) | 1 Sonnet [S3]; 1 Haiku [H2] blind + mm3local | 50 min |
| 2 | T233, T234 | Live, World news (closes T220) | 1 Sonnet [S3] each, run one after the other; 1 Haiku [H2] each | 40 min each |
| 3 | T235, T236 | Quality (closes B1), Map | as above | 40 min each |
| 4 | T237, T238 | Work, Training | as above | 45 min each |
| 5 | T239 | Rules | as above | 30 min |
| 6 | T240 | Combined real-viewer gap tally and the LOST yes/no batch for the owner | script + 1 Haiku [H2] blind | 20 min |

Totals: about 9 Sonnet [S3] runs, about 10 Haiku [H2] checks, about 9 local MM3 runs. No hosted calls, no GPU, no Opus unless a blind check splits by more than 10 percent (then Opus [O3], with the owner told first). Each run is under 1 hour, with a PID-verified stop armed at launch. Builders run one at a time, because all of them edit one file (`viewer.html`). Parallel builders would conflict.

## G. Open questions for the owner (yes/no)

1. Is this correct: each tab may be committed locally on its own after its checks pass, and nothing is pushed?
2. Is this correct: L3906 is your yes to edit `viewer.html` tab by tab, and you look at each tab in Chrome after it is wired (Engine counts as already accepted, L3892)?
3. Is this correct: the Engine "window 104 vs 105" tile may wait as "not served yet", and adding those fields to `/ops` (`cp.mjs`, with a viewer restart) needs your yes?
4. Is this correct: Story's unused `storyOld` should be rendered in Story's history fold, so that its 22 old strings are kept?
5. Is this correct: "v6b-student is the challenger" is stale (the data says it is live) and may be marked stale inside its fold?
6. Is this correct: old-record folds stay until you answer the LOST batch, and none is deleted before then?
