# Card intake: making work cards readable

Terms used here. A **card** is one task line in the research ledger (the record kept by `cp.mjs`). **Why** is the card's reason field. **Needs** is the list of cards that must pass first. A **soft rule** lets a line through and logs a warning; a **hard rule** refuses it. **MM3** is the yes/no review tool. **SE** means standard error, which is how much a score moves by chance.
Sources: the real cards T287, T289, T290, T291, T292, T293 and T294 (read through `cp.mjs brief` and their task lines), `.ledger/cp.mjs`, `.ledger/engine.mjs`, `.ledger/viewer.html` and `.ledger/AGENTS.md`.
Missing: `methods/acceptance-criteria.md` is cited in AGENTS.md:44, but no such file exists under `knowledge_pipeline/`. `test/engine.test.mjs` is cited in AGENTS.md:94, but the `.ledger/` folder has no `test/` folder.

## A. Diagnosis: what is wrong in the real cards

| # | Defect, quoted | Owner complaint |
|---|---|---|
| 1 | Titles open with plan codes: "A1 pilot: freeze 300 queue stories…" (T287), "C1 and C2: sagas on…" (T292), "C3 retention gate…" (T293), "B5 pull-out test…" (T291). Across the ledger, 39 of 282 titles start with a letter-number code and 12 of 282 contain a task id. | Codes like A1, B5, C3 and T-ids in titles |
| 2 | Every why opens with the same lookup string: "owner yes L4302, decisions D76 to D80; plan integration-2026-12-05/plan-pack-2026-12-12/MERGED-PATH.md and MEASURES.md (measured baselines, blind-checked 15 of 15)". It appears on T287 and T289 to T293. Across the ledger, 107 of 282 whys hold a line id, a decision id, an MM3 id or a `.md` file. | Why fields full of things to look up |
| 3 | The real reason is buried after "Goal in plain words:". T294 is worse: "owner D77 (L4304) triggered by T290's failed line (L4360)… frozen rule 0.8578… prediction at L4366". | Numbers and ids in the why |
| 4 | Words that need a glossary: "sagas", "ECB+", "slow pass", "leave-topic-out", "replay pin", "Power check from baseline standard errors". | Text that needs a lookup |
| 5 | Three steps is the default. 160 of 282 cards have exactly 3 steps (74 have 2, 33 have 4). The split is by verb, not by output. T287 step 3, "Check complete, time per story, multi-publisher count", packs three checks into one step. | Fixed step count, not grouped |
| 6 | One run-on criterion joins three tests with "or", plus a path and a side note. T287: "FAIL if the 300-story pool is not hashed in data/ first, the window is not complete (slow records = traced) in 40 min at p90 5.59 s/story, or multi-publisher stories are not counted". "Counted" has no number. T290 adds "(L3043). Test is worn (4 scorings)". | Acceptance not cleanly measurable; file links outside needs |
| 7 | Needs can hold only task ids. An unknown id is refused (engine.mjs:135). The files a card uses have no field of their own, so they leak into the why. | Files belong in needs |
| 8 | `brief` cuts each criterion to 68 characters (engine.mjs:470, `fit(a, LIMITS.width - 12)`), so an agent sees "…hashed in data/ first, the window…". The viewer shows the full text (viewer.html:1442). | Acceptance not readable |

**What the tool can and cannot hold today.**
- **Fields `add` accepts** (cp.mjs:231-234): `--title`, `--why`, `--acceptance` (repeatable), `--step` (repeatable), `--stage`, `--domain`, `--capability`, `--goal`, `--validator`, `--needs` (task ids), `--severity`/`--blast` (bugs only) and `--wave`.
- **Limits** (engine.mjs:16): `title: 60, goal: 90, criterion: 200, criteria: 6, steps: 4, step: 60`.
- **Title:** a soft rule on presence and length only (engine.mjs:131, using `short()` at :85-89). Content is never checked.
- **Why:** stored as given, default empty (engine.mjs:289). There is no check at all: no length limit and no content check.
- **Steps:** a soft rule allows 1 to 4 (engine.mjs:140-141). The "2 to 4" in AGENTS.md is only advice. The only related check fires when a card starts with zero steps (engine.mjs:166).
- **Acceptance:** a soft rule on count (1 to 6) and length (200 or fewer) (engine.mjs:132-134). No check on numbers or denominators.
- **Needs:** a hard rule that each id exists (engine.mjs:135), which also makes loops impossible. Not covered: a files field, an MM3 field or a confidence field.
- **Extra fields:** the engine keeps any extra field on a line (AGENTS.md, "Add a field to a line"). The viewer shows only the known fields.
- **No edit verb:** the writing verbs are add, start, step, note, done, engine, measure, block, drop, verdict, exception, focus and decision (cp.mjs:229-260). A title cannot be changed after it is written.

## B. The card shape: six fields

| Field | Rule (one line) |
|---|---|
| Title | What the card produces, in plain words, 60 characters or fewer. No ids, no codes, no jargon. |
| Why | One or two sentences: who gains, and what it unblocks or decides. No ids, numbers or files. |
| Steps | 2 to 4. Each step is one output you could point to, such as a file, a score sheet or a rule. Actions that make the same output are one step. |
| Acceptance | One test per line: a number, its denominator ("x of N", "%"), the bar and its basis in words. |
| Needs | (a) Cards that must pass first, shown by their titles. (b) Files used: data, plan, code. This is the only place paths go. |
| Intake check | MM3 verdict on the card text (pass or fail), with its run id kept here and not in the why. |

Stage, domain, capability and goal stay as they are: they are the card's place in the pipeline, picked from lists.

**Rewrites.** Each step below is grouped by its output. Contents are faithful to the task lines. Bars are copied, not changed.

**T287.** Before: "A1 pilot: freeze 300 queue stories, run chain, time it".
- Title: Freeze a 300-story test batch and time a full read of it
- Why: Later work, like the compact store and linking stories across days, needs one fixed batch of real news in which the same story comes from several outlets. Without a fixed batch, results cannot be compared.
- Steps:
  1. Frozen batch: 300 stories with repeats, fingerprint saved.
  2. Timed read: the whole chain on the batch, every story logged.
- Acceptance:
  - The fingerprint is saved before the read starts (yes/no).
  - 300 of 300 stories finish within 40 minutes.
  - 90 of every 100 stories take 5.59 s or less each (basis: the speed measured in the plan).
  - Stories carried by 2 or more outlets are counted and printed, as a number of 300.
- Needs: "Register of data and judges already used" (passed). Files: the plan, the measures and the `data/` folder.

**T292.** Before: "C1 and C2: sagas on Current Events day-windows".
- Title: Link a story that returns on later days, by who is in it
- Why: A reader should see that today's leadership fight is the same story as last week's exposé. This tests whether linking by the people and groups named beats chance, before anything is built on it.
- Steps:
  1. Size check: the test days can show a real difference.
  2. Score sheet: linking by people and groups compared with a shuffled control.
- Acceptance:
  - The size check is printed before any linking score (yes/no).
  - Linking beats the shuffled control by 2 SE or more, over the 31 to 39 day-windows of the Current Events set.
- Needs: the register card (passed). Files: the Current Events day-window data. That data path was not verified.

**T293.** Before: "C3 retention gate: drop raw text after verified quotes".
- Title: Stop keeping full article text once the store is proven
- Why: If the compact store answers questions as well as the full text, and every quote in it is exact, the full text no longer needs to be kept.
- Steps:
  1. Proof: every quote is checked word for word, and the answers with and without the full text are compared.
  2. Rule: when the text may go, and a list of what is lost.
- Acceptance:
  - 0 of all stored quotes fail the word-for-word check.
  - 0 of the pull-out questions get a different answer without the full text.
  - No text is deleted by this card. Deleting data is the owner's call (CLAUDE.md).
- Needs: "Store builder" (passed) and "Pull-out test: store vs raw" (waiting).

## C. Intake checklist: all ten must be yes before `add`

| # | Check | Machine check? | Tool today |
|---|---|---|---|
| 1 | The title is 60 characters or fewer and has no task id or letter-number code. Regex: `\bT\d+\b`, `^[A-Z]\d+\b`. | yes | length only (engine.mjs:131); content needs a new rule |
| 2 | Title, why, steps and acceptance hold no path, link or lookup id. Regex: `/`, `\.(md\|json\|py)`, `https?:`, `\bL\d{3,}`, `\bD\d+`, `MM3-\d+`. | yes | new rule |
| 3 | There are no date or time literals outside needs. Regex: `\d{4}-\d{2}-\d{2}`, `\d{1,2}:\d{2}`. | yes | new rule |
| 4 | The why is present, 200 characters or fewer, and has no ids. | yes | none: why is unchecked (engine.mjs:289) |
| 5 | There are 2 to 4 steps, each 60 characters or fewer. | yes | 1 to 4 (engine.mjs:140); the minimum should be 2 |
| 6 | Each step names a different output, and no two steps make the same thing. | no, MM3 question | none |
| 7 | Each criterion has a number and a denominator (`\d` plus "of", "%", "per" or "over"), or is a yes/no fact. | partly | count and length only (engine.mjs:132-134) |
| 8 | Every card that must pass first is in needs. | ids yes | ids must exist: hard rule (engine.mjs:135) |
| 9 | The files used are listed in needs, and each path exists on disk. | yes | no field: add `--file`, kept as an extra field |
| 10 | The MM3 intake check passed, with its run id on the card. | yes (field present) | no field: add `--intake mm3:<run>` |

**Where new rules go.** Put each new rule in `engine.mjs`, in `check()`, under `case 'task':` (engine.mjs:128-155), as a `soft()` call. Reuse `short('why', 200)` for check 4. The new flags `--file` and `--intake` go in cp.mjs `LINE_VERBS.add` (cp.mjs:231-234). To show them on the Work page, add them to the viewer's task panel next to Needs (viewer.html:1443), and to `view()` task mapping (cp.mjs:183-187). As AGENTS.md describes, a new rule needs a test and a new contract version's `rules/ledger.yaml`. The test folder does not exist yet (see the top of this file). Every new rule starts as a warning, the kit's normal path.

## D. How MM3 fits

Run one MM3 check after the machine checks pass and before `add`. The input is the card text only: title, why, steps, acceptance and the needs titles. It asks four yes/no questions:
1. Could a reader who has not seen the plan say what this card produces and why, from the title and why alone?
2. Does each step name a different output?
3. Can each criterion be marked pass or fail from a number the run prints?
4. Does any word need a glossary?

The gate is 4 of 4 yes at MM3's high confidence. Anything else gets one rewrite and a second check. If it fails again, the card goes to the owner as written, with the failing question. The cost is a fraction of a cent per call on the hosted tool (from MM3's own instructions). Card text holds no article text, so the hosted tool is allowed under CLAUDE.md. `tools/mm3local` is the local option. No MM3 run was made for this note, so it claims no MM3 evidence. The confidence wording depends on MM3's output format and was not verified.

## E. What not to add

- No new "summary", "context" or "background" field. The why is the only prose.
- No glossary file. If a word needs one, the card is rewritten.
- No fixed step count, step templates or sub-steps.
- No MM3 check on step closes, notes or verdicts. Intake only.
- No hard refusals at first. Warnings first, enforced later through the kit's normal three-task path.
- No second copy of the plan in the card. Needs points to it.

## F. Open questions for the owner

1. Titles cannot be changed after they are written (there is no edit verb). Should open cards be fixed by dropping and re-adding them under new ids, or should we add a "retitle" line to the kit? I recommend the retitle line: it keeps the ids and the history.
2. Should old passed and failed cards keep their codes? I recommend fixing only the open cards and leaving finished history as it is.
3. Should the plan codes (A1, B5, C3) live on anywhere? I recommend keeping them only in the plan file, which is listed in needs, never in the card text.
