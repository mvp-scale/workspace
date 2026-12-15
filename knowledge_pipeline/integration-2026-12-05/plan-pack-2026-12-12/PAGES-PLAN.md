# Pages plan: the eight left-hand pages of the ledger viewer (2026-12-14)

Source: owner words L4865; viewer `knowledge_pipeline/.ledger/viewer.html`; data from `:18766/data` built 2026-12-14 20:22 UTC. World news is out of scope (owner).
Read from the files only. Nothing was rendered, so every "above the fold" claim below is a step to measure first, not a reading.

## (a) The rule

Every page serves knowledge pipeline contract v2.0 (Read, Understand, Extract, Connect, Knowledge, World state, Decision).
"Above the fold" means visible without scrolling at 1424x771. Within 2 seconds, that area answers four things:
(1) state now: red, amber or green plus one line;
(2) the last 3 events, each with "x min/h/d ago";
(3) one link to more;
(4) how old the data is, with a stale flag.
Any detail is one click away, never two. Each block is 25 words or fewer. No raw dates or "UTC" on screen; dates appear only in hover text.

## (b) Page by page

Terms used in the table:
- **Strip**: the shared top block built once (section d).
- **Fold**: a closed section that opens on click.
- **Raw date**: text like `2026-12-11` or `UTC` shown on the page.
- **Check script**: a headless page check (no user Chrome) at 1424x771 that counts strip parts, words, raw dates and clicks.

Today, every page opens with a health line about the poller (`statusBar`, line 1853), not about the page itself.

| Page | Today vs the 4 answers | Clicks to detail | Raw dates? | First change | Pass line (fails if not met) | Size |
|---|---|---|---|---|---|---|
| Story | (1) yes: "Not ready: x of 7 stages pass". (2) no recent events. (3) yes. (4) no data age. | 1 (stage row opens its sheet) | yes: the gate "last 2026-12-11" | Strip. The last 3 events are the newest gate readings or verdicts on the 7 stages. Data age is the newest window. | The check script finds all 4 strip parts, 3 events matching `ago$`, and 0 raw dates above the fold. | S |
| Engine | (1) partly: the headline mixes "models adopted" and "fields clear bar". (2) no. (3) yes. (4) no time shown anywhere. | 1 (a score opens its gate) | no, because no time is shown at all | Strip. The state is fields clearing the bar out of 7 stages. The last 3 events are the newest `engine.measures` readings with "ago". Data age is the newest measure. | 4 of 4 strip parts. The data-age text changes when a newer measure lands (test on a copy). | M |
| Live | (1) yes, but in a long h2 sentence. (2) 8 finished rows with reasons of up to 220 characters. (3) yes. (4) only the rail "Updated x ago". | 1 (fold) | yes: `utc()` on finished runs, plus day group headers | Replace the h2 sentence and the 8-row table. The strip shows the last 3 finished runs as name, result and "x ago". The full table moves into a fold. | 0 raw dates or "UTC" on the whole page front. 3 finished rows, each ending in `ago`. Strip has 40 words or fewer. | M |
| Map | (1) partly: "x of 27 conquered". (2) no: nothing shows change, so stale work is invisible. (3) yes. (4) no. | 1 (a square opens its capability) | no, because no time is shown at all | A "changed in 7 days" row: each capability before → after (untouched, explored, conquered), rebuilt from the start, done, verdict and drop times in task history. | The strip shows a count of changed capabilities and up to 3 before → after rows. The counts equal a separate recount from `ledger.jsonl`. With 0 changes, the strip is amber: "no movement in 7 d". | M |
| Work | (1) yes: column counts. (2) no. (3) yes. (4) only the build time, as a raw date. 8 in progress (T295, T328 to T334), all shown as "2 of 2 steps" with no outcome. 6 ready, 4 waiting. | 1 (a card opens its sheet) | yes: "Last activity 2026-12-14 10:43 (x h ago)" in the fold tables | One status chip on each in-progress card: "scored pass, waits close", "scored fail, waits close", "running n of m", or "idle over 48 h". It is read from the last note starting "VERDICT" until a formal verdict exists. | 8 of 8 in-progress cards carry one chip from that set. A blind recount from the ledger matches every chip (T328 and T329 fail, T330 to T334 pass, T295 at 1 of 4). | M |
| Training | (1) yes: "x of 3 fields clear". (2) no. (3) yes. (4) "newest 2026-..". | 1 (fold) | yes: "newest", "updated" and job times | Strip only. The state is grey "waiting for BitMob training" until a run is active. The last 3 events are the newest curves with "ago". Data age is the `training.json` update time. | 4 of 4 strip parts. 0 raw dates on the page front. The stale flag shows if `training.json` is over 7 d old. | S |
| Quality | (1) yes: "x of 49 checks pass". (2) no. (3) yes. (4) "Last read" column holds raw dates; the newest reading is 3 d old, with no flag. | 1 for open failing chain stages; 2 for the rest (fold, then row) | yes: "Last read" column | Strip and "ago" only. The page focus waits on the owner's question (ask 1). Folds open at one click to the gate row. | 4 of 4 strip parts. Every gate is 1 click from the front. A stale flag shows when the newest gate reading is over 72 h old (today it would show). | S |
| Rules | (1) yes, but its own text says the rules "govern how tasks are written, not the seven stages", so it is off focus. (2) no. (3) yes. (4) no. | 1 (a row opens its rule) | no, because no time is shown at all | Strip. The state reads "bars lowered: 0" (from the ratchet record) plus the strict-rule count. The last 3 events are the newest `warning` entries in task history with "ago". The scope waits on ask 2. | 4 of 4 strip parts. The "bars lowered" count equals `D.ratchet.relaxations.length`. 3 events end in `ago`. | S |

## (c) Order, with why

0. **Check script and baseline.** Record words above the fold, raw-date counts and clicks for each page before any edit, with a prediction in the ledger. Pass lines need a baseline.
1. **Shared strip, `ago` and data age (section d).** One build gives every page answers 2 and 4.
2. **Live.** The owner named it as too dense and showing dates. It is the biggest gap against the rule.
3. **Work.** 8 in-progress cards show no outcome. The chip says where each one stands.
4. **Map.** Without the "changed" row it goes stale silently, the owner's stated failure.
5. **Story, then Engine.** They have state already and need only the strip and recent events.
6. **Rules and Quality, after asks 1 and 2.** Their focus is the owner's call, so build only the strip until then.
7. **Training.** The owner says it is fine until BitMob training starts, so it gets the strip only.

## (d) Shared pieces, built once

- **One "x ago" formatter.**
  - `ago()` already exists at line 221. Make it the only one.
  - Remove `utc()` at line 343 and Work's `ageTxt` at line 678, which measures against the build time and not now.
  - Replace every `.slice(0, 10)` and `.slice(0, 16)` date on screen.
  - Exact time goes into hover text only.
- **One data-age stamp.** `asOf(ts, staleAfter)` gives "data 12 min old" and turns amber or red past the limit.

  | Page | Data source | Stale after |
  |---|---|---|
  | Story, Engine | newest window or measure | 24 h |
  | Live | heartbeat | 10 min |
  | Work, Map | ledger build | 10 min |
  | Quality | newest gate reading | 72 h |
  | Training | `training.json` | 7 d |
  | Rules | ledger build | 10 min |

  These limits are set here, before any results.
- **One top strip.** `topStrip({tone, line, events[3], link, asOf})` sits first on every page. It replaces `statusBar` there. Health moves to the Live strip and the rail dot.
- **One recent-events helper.** It reads task history (start, done, verdict, drop, warning), run history and gate history, and returns the newest 3 with "ago". Every page filters it by its own kind of event.
- **One check script.** Headless, at 1424x771 and 390 wide. It counts strip parts, events ending in `ago`, raw-date matches (`20\d\d-\d\d-\d\d|UTC`), words in the strip, and clicks to detail. It writes to `data/probe-runs-v2/`.

## (e) Owner asks (batched)

1. **Quality: which one question does the page answer?** Options, none chosen:
   - (a) Which contract v2.0 checks fail now, per stage?
   - (b) Does each stage meet its bar against outside truth?
   - (c) Which checks changed between pass and fail in the last 7 days?
   - (d) Which checks were never measured, and what would it take to measure them?
2. **Rules: what is it about?**
   - (a) Contract rules: the bars, "no bar lowered", the frozen-replay rule.
   - (b) Ledger writing rules, as today.
   - (c) Both, with (a) at the top.
3. **Commit to close T328 to T334.** Their formal verdicts wait on a commit, which is owner-only. This empties 7 of the 8 in-progress cards.
4. **Go-ahead to edit `viewer.html`** in the order in (c). Each page gets a ledger prediction and a pass line first, and no restart of bench :18770.
