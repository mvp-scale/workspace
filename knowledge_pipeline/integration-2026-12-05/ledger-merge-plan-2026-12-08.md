# Ledger merge plan (2026-12-08), task T230

Planner [O3] (Opus; digit from the caller's label, `effortLevel` is not set in settings.json, so not confirmed live). Read-only on the code. Inputs: `ledger-merge-studies-2026-12-08.md` (four Sonnet studies), plus my own spot-checks below. Terms: **ledger** = the research ledger `knowledge_pipeline/.ledger/ledger.jsonl` (written only by `cp.mjs`, rules in `engine.mjs`). **OLD** = the World Engine ledger `ledger/ledger.jsonl` (reference only). **Receipt** = a record that lets anyone re-find and re-check a number: the command, the file and its hash, the value, and what it was measured against. **Typed record** = a line whose meaning is a field, not a word inside free text.

## 1. Bottom line

1. **MERGE (option C):** keep the current hash-chained ledger and its viewer as the one record, add typed records (prediction, score, correction, owner words, receipt) as fields on existing line kinds, link receipts to the pipeline's own `chain.jsonl` and `run.json`, and bring the OLD ledger's calibration and pinned evidence in as concepts and as a read-only mirror. Never rewrite the old lines.
2. Why: the current chain is intact (`node cp.mjs check`: 3,874 lines replay, file hash unchanged before and after), and 10 of its 13 defects can be fixed with a field or a rule. No replacement candidate has both the hash chain and the task, rule and viewer machinery, and every one of them would put the 3,874 lines at risk.
3. Phases 0 to 3 need no live pipeline code. Phase 1 needs the owner's yes for a contract release and a commit. Phase 4 (answers that trace back to their source, T215/T225) is live pipeline code and owner-only.

Anchor warning: ledger line L3874, written before the studies, already predicted MERGE at 70%. This plan agrees with it, so the voters should judge the options table without seeing that line (section 5, risk R1).

## 2. Spot-checks of the studies (data, not story)

| Study claim | Checked against | Result |
|---|---|---|
| Kinds: 2,453 notes, 483 steps, 26 verdicts, … | python over ledger.jsonl | **Correct** (also 23 drop, 2 focus) |
| who `S?` 1,497; `agent` 265 | python | **Correct** (`S2` 1,095, `S3` 678, `corey` 7) |
| PREDICTION 533, SCORE 581, CORRECTION 59, OWNER WORDS 44 notes | python | **Correct** (58 owner-word lines in total: 44 note + 14 decision) |
| Notes over 1,000 chars: 831; over 2,000: 127; longest 3,869 | python | **Correct** |
| `--who` defaults to `agent` at cp.mjs:376 | `sed` cp.mjs | **Correct** |
| B-digit ids treated as bugs (engine.mjs:147, 290) | grep | **Correct**; engine.mjs:17 is the ID regex `^[TB]\d+$` |
| rules/ledger.yaml says kit v1.0 under contract v2.0 | grep | **Correct** (line 1: "Kit v1.0") |
| chain_walk hard-codes the span link to False | chain_walk.py:43 `ok4 = False` | **Correct** |
| window 105 chain: 78 lines, fields seq, prev, sha | python | **Correct**; run.json holds code_hash, file_sha, model_sha, check_cmd |
| OLD: 1,595 lines, `by` = claude on all, no prev | python | **Correct** |
| OLD "idle since 2026-11-12" | python on ts | **WRONG**: 179 lines on 2026-12-04 and 2026-12-05 (last 2026-12-05T23:17) |
| OLD evidence basis "code 228, mm3 122, file 116, item 53, stated 9" | python | **Incomplete**: also `source` 19 and one with no basis |
| 152 done tasks with no verdict line | python | **Correct** |
| (new) engine refuses any unknown kind from line 1 | engine.mjs:10, 104 (`bad-kind` is a day-one rule) | New kinds need an engine change; fields on existing kinds do not ("the engine accepts extra fields and keeps them", AGENTS.md) |

## 3. Options

Scores run 1 (bad) to 5 (good); criteria come from study 4's requirements. B has three honest candidates.

| Criterion | A Correct in place | B1 Replace with OLD | B2 Replace with a chain.jsonl-style store | B3 Replace with git notes or another append-only log | C Merge |
|---|---|---|---|---|---|
| Receipts | 3: a receipt field, but no join to pipeline files | 4: evidence pinned by sha256 plus cmd | 4: seq, prev and sha already exist | 2: a git note pins a commit, not a file value | **4**: receipt field plus a join to chain.jsonl and run.json |
| Data (numbers findable) | 3 | 3: has numbers, no runs | 4 | 2 | **4** |
| Decisions (who, why, what it replaced) | 4: typed correction and owner lines | 3: numbered D with why, but `by` is always claude | 1: none | 2 | **4** |
| Process (tasks, steps, rules, verdicts) | 5: kept as is | 1: none of it | 1: none of it | 1 | **5** |
| Readability (bottom line first) | 3: a length rule | 2: CLI only, no viewer | 1 | 1 | **4**: length rule plus one endpoint |
| Integrity of the 3,874 lines | 5: untouched | 1: re-hash or abandon | 1: re-hash or abandon | 2: copied, not chained | **5**: untouched, index on the side |
| Cost and risk | 4: small kit edits | 1: rebuild the rules and the viewer | 1: build a new engine | 2 | **3**: A plus one join script plus a mirror |
| Reversibility | 5: `git checkout` | 2 | 2 | 3 | **4**: each phase has its own undo |
| Owner-only gates touched | 3: contract release, commit | 2: drops the contract rules | 1: live pipeline files | 1: every write is a commit (owner-only) | **3**: release and commit; phase 4 is live code |
| **Total (of 45)** | 35 | 19 | 16 | 16 | **36** |

What each option would NOT fix:
- **A:** numbers still cannot be traced to the pipeline file that made them; 253 scored OLD predictions and their calibration stay outside; T215 source pointer.
- **B1:** loses the hash chain, the tasks, the owner-only rules and the viewer; CLAUDE.md labels OLD reference only.
- **B2:** chain lines have no timestamp, no who, no kinds and no rules; it is a log of an item's journey through the stages, not of decisions.
- **B3:** every write would be a commit (owner-only); no rules engine. Other open-source logs (a SQLite table with append-only triggers; a transparency log such as Trillian or Rekor, which needs a server) add a dependency and give nothing the current sha256 chain lacks. Not checked against vendor docs in this session: my own reading. The in-toto "link" format (command, input hashes, output hashes) is worth borrowing as field names only.
- **C:** does not make any number correct (a receipt proves where a number came from, not that it is right). Old free-text lines are only classified by a heuristic, never re-typed. T215 still needs phase 4.

A and C differ by one point. C is A's phases 0 to 2 plus the receipt join and the OLD mirror, so choosing C does not delay A. If phase 3 fails its pass line, the honest result is A (risk R3).

## 4. Recommended design

### 4.1 Record types (fields on existing kinds, so no `bad-kind` change)
Each new record is an existing kind (`note`, `decision`, `verdict`) plus a `rec` field. Old readers ignore unknown fields.

| rec | Kind | Required fields | What it replaces today |
|---|---|---|---|
| `prediction` | note | `bl`, `p` (0 to 1), `check` (the command or file that will score it), `fails_if` (pass line), `due` (run id or date) | "PREDICTION …" in free text (533 notes) |
| `score` | note | `bl`, `of` (the prediction line id), `outcome` right, wrong or partial, `value`, `receipts[]` | "SCORE …" with no link (581 notes) |
| `correction` | note | `bl`, `corrects` (line ids), `was`, `now` | "CORRECTION …" with no link (59); `supersedes` used 11 times |
| `owner` | note | `who: corey`, `quote` (verbatim), `said_at` (date, session id), `bl` (agent reading, kept apart from the quote) | "OWNER WORDS" in free text (58 lines) |
| `decision` | decision (existing) | `bl`, `why`, `receipts[]`, `replaces` (line or decision id), `authorised_by` (owner line id or rule id) | free text; 14 of 58 owner lines are decisions |
| `receipt` | an entry in `evidence[]` | `{type: receipt, run_id, seq, sha, cmd, file_sha, value, gate, truth_source}` | `file`/`command` evidence with no sha (240 + 21) |
| `verdict` | verdict (existing) | add `checker` (a different who), `split` (reviewers that disagreed) | 26 verdicts; 365 verdict-like notes |
| `run` | note | `run_id`, `cmd`, `code_hash`, `started`, `ended`, `pid`, `status` | heartbeats are overwritten today |

### 4.2 Required `who`
- Shape `<letter><digit>:<model id>`, for example `S3:claude-sonnet-…`; `corey` for owner lines; `cp` for the tool. A `?` digit is allowed with a warning (1,508 existing `S?`/`O?` lines).
- Rule `who-shape` (soft, then enforced after three tasks break it, per AGENTS.md "Add a rule in warn mode"). `cp.mjs` stops defaulting to `agent` and warns when `--who` is missing (fixes B1, L3743 to L3747).
- Rules `prediction-fields`, `score-links-prediction` (refuse a score whose `of` is not a prediction on the same task), `correction-names-line`, `owner-has-quote`, `receipt-shape`: all soft first.

### 4.3 What the viewer shows: one endpoint
- `/data` gains one `records` block: open predictions (no score yet, past `due` first), corrections drawn against the lines they correct, owner words (the quote apart from the agent reading), the receipts for each gate with resolve true or false, and calibration (hit rate and Brier score, the mean squared gap between the stated probability and the outcome, from scored predictions).
- `/ops`, `/training` and `/history` fold into `/data` later, behind one timer (study 1, defect 12). Not in the first change.

### 4.4 Readability, enforced
- `bl` (bottom line): one sentence of at most 160 characters, required on every `rec` line; the viewer shows `bl` first and the detail on click.
- Soft rule `note-too-long`: a note text over 600 characters warns "put detail in a file, cite `file:<path>`". Baseline: 831 notes are over 1,000 characters.
- Commands and tables go into a file cited by a receipt, not into the note.

## 5. Migration phases

"Owner-only" follows /workspace/CLAUDE.md: contract release, live pipeline code, commit or push, restarting the bench at :18770, deleting data.

| Phase | What | Undo | Prediction (probability) and pass line that can fail | Owner-only? |
|---|---|---|---|---|
| 0 No-code checks | A read-only python script lists tasks whose last prediction has no later score, open tasks with no line since a date, done tasks with no verdict, and owner words not in decision kind | delete the script; nothing else is touched | 75%: it reproduces today's baselines exactly (44 of 138 tasks with an unscored last prediction; 3 stale open tasks T153 to T155; 152 done with no verdict; 58 owner-word lines). **Pass:** reruns are identical, and a blind Haiku on 20 flagged items finds 16 or more true | No |
| 1 Typed records and required who, soft | `rec` fields and flags in cp.mjs; soft rules in engine.mjs; tests; `who` no longer defaults to agent; contract v2.1 `rules/ledger.yaml` names the rules and fixes the "Kit v1.0" header | `git checkout` cp.mjs and engine.mjs; v2.1 left unreleased | 70%: replaying a **copy** of the ledger (scratch folder) under the new engine refuses 0 of the 3,874 old lines, `npm test` passes, and one prediction to score pair round-trips. **Fail:** any old line refused, or more than 10 new warnings per 100 new lines in the first week | **Yes**: contract release and commit. Code edits on a branch are not owner-only |
| 2 Index for the old 3,874 lines | A derived file `ledger-index.jsonl` (line id → rec guess, linked ids, confidence), rebuilt from the ledger and never written into it | delete the index file | 65%: covers 3,874 of 3,874 lines, ledger sha256 unchanged (today f9e45715…1c01), and a blind Haiku agrees with 45 or more of 50 random rows | No |
| 3 Receipts linked to chain.jsonl | A reader that resolves `receipt.sha` and `file_sha` against `runs-e2e-<n>/trace/chain.jsonl` and `run.json`; `/data` shows resolve true or false; replay refuses a decision whose receipt does not resolve (soft first) | `git checkout`; receipts stay as plain evidence | 70%: for window 105, every receipt written resolves (100%), and a deliberately altered sha in a test is flagged. **Fail:** any honest receipt fails to resolve | No for the reader (it only reads pipeline files). **Yes** for the commit and the contract rule |
| 4 Decider source pointer (T215/T225) | The decider writes an edge, statement or span key, so an answer traces back to its source text | revert the live code | Bar set in T225 before the run, not here. Today 0 of 98 answers resolve (L3659) | **Yes**: live pipeline code |
| 5 Import OLD concepts | A read-only mirror `old-ledger-mirror.jsonl` with `source_id` (S-, R-, E-, D- ids kept as they are, never renumbered). Only open OLD items that are still relevant are appended to the ledger as new typed lines citing their `source_id` | delete the mirror; appended lines get a correction | 80%: calibration recomputed from the mirror equals the OLD figures exactly (253 scored, hit rate 0.53, Brier 0.182). **Fail:** any mismatch | **Yes** for any append: CLAUDE.md marks OLD reference only "unless the owner asks"; the mirror itself is read-only |

Order: phases 0 and 2 can run now. Phase 1 waits for the owner's yes on the contract release. Phase 3 needs phase 1. Phase 5 needs phase 2. Phase 4 runs on its own owner track.

## 6. Risks and what would prove this wrong

| # | Risk or counter-claim | Check that decides it |
|---|---|---|
| R1 | The plan is anchored on L3874's MERGE prediction | Blind voters get section 3 without L3874 or section 1; if 2 of 3 pick another option, re-plan |
| R2 | The chain is less sound than it looks | `node cp.mjs check` on a fresh copy and an independent sha256 recompute of every `prev`; any break makes REPLACE (B) live again |
| R3 | C adds nothing over A | If phase 3 resolves fewer than 100% of honest receipts, or `/data` receipts are never cited by a decision within 2 weeks, fall back to A and record it |
| R4 | The text heuristic mis-types old lines (phase 2) | Blind Haiku sample, bar 45 of 50; below it, the index shows "untyped" instead of a guess |
| R5 | Agents keep writing free text (fields ignored) | Two weeks after phase 1: at least 80% of new prediction- and score-like notes carry `rec`; otherwise move the rules to enforce |
| R6 | Warning noise (87 warnings already) hides real faults | Warnings per 100 new lines at most 10; above it, tune the rule before enforcing |
| R7 | A receipt is taken as proof that a number is right | The viewer labels receipts "where from", never "verified"; correctness stays with the verdict by a different checker |
| R8 | The 7-day article-text expiry breaks a receipt later | Receipts pin `text_sha1` and the chain sha, never the text; a resolve check after 8 days on window 105 must still pass |

## 7. Questions for the owner (yes or no)

1. Is this correct: you want the current hash-chained ledger kept as the one record, with typed fields added and no old line ever rewritten (MERGE), rather than replaced?
2. Is this correct: we may change `cp.mjs` and `engine.mjs` on a branch and prepare contract v2.1 for the new rules, but releasing v2.1 and committing need your yes first?
3. Is this correct: the OLD ledger becomes a read-only mirror with its own ids, and only open OLD items you approve are added to the ledger as new lines?

## 8. Voter amendments (three Sonnet voters, 3 of 3 PICK C; added by the main session, not by the planner)
- Voter 1 (integrity): ship new rules as soft only, plus a mechanical check that the first N bytes of the live file are identical before and after; use a snapshot (line count plus last-line hash) for baselines, because the live file grows (3,874 then 3,875 lines during the review) and the pinned sha in this plan is already stale; warn rules apply only to lines after a marker line, so old lines never trigger warnings; hold phases 1, 4 and 5 for the owner.
- Voter 2 (owner readability): the bl line must lead with the outcome (pass, fail or the number) and cite the receipt id, not only be at most 160 characters; add a 600-character soft limit on note text; add a needs-you panel listing open owner asks and unscored predictions with due dates; the 3,874 old lines get only a heuristic index, so quality is mixed for a while.
- Voter 3 (pipeline unification): the receipt record resolves only in part today (run_id, seq, sha, truth_source exist; a cmd per receipt, a per-value file_sha, a gate field and a keyed value do not); pin the sha256 of run.json because it is mutable and not in the chain (seq 0 has prev = run_id, a name not a hash); a receipt carries the Q-id and takes its truth_source from the contract; phase 3 is feasible read-only but its receipt evidence type is a kit and contract edit (contract release is owner-only); decisions still cannot reach the claim inside an item until the decider carries a pointer (phase 4, T215, 0 of 98).
