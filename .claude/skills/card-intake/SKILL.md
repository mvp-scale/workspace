---
name: card-intake
description: Write or fix a work card in the research ledger (node cp.mjs add or reword) so a person can read it. Use before any `cp.mjs add`, when rewording an open card, or when asked to file, write, tidy or intake a task. Covers the title, why, grouped steps, measurable acceptance, needs with files, and the MM3 intake check.
---

# Card intake: write the card so the owner can read it

The owner reads cards on the Work page. If a card needs a lookup, it has failed. Never file a card without this checklist.

## The card has six parts

| Part | Rule |
|---|---|
| **Title** | What the card produces, in plain words. 60 characters or fewer. No task id, no plan code (A1, C3), no jargon. |
| **Why** | One or two sentences, 200 characters or fewer: who gains and what it unblocks or decides. |
| **Steps** | 2 to 4, by content. Each step is one output you could point to (a saved batch, a score sheet, a rule). Actions that make the same output are one step. 60 characters or fewer each. |
| **Acceptance** | One test per line, "FAIL if ...", with a number and what it is out of ("x of N"), or a plain fact ending "(yes/no)". Method: `knowledge_pipeline/.ledger/methods/acceptance-criteria.md`. |
| **Needs** | Cards that must pass first (`--needs`), and the files the work uses (`--file`, one per file). This is the only place ids and paths go. |
| **Intake** | The MM3 check of the card words: `--intake MM3-<run>:pass` (or `unsure` / `fail`: say what it was). |

Plus its place in the pipeline: `--stage --domain --capability --goal`, picked from the contract lists.

## Plain words: what must not appear in title, why, steps or acceptance
Task ids (T12, B3), line ids (L4302), decision ids (D77), MM3 ids, file names, paths, links, commit ids, dates, clock times, plan codes. If you need one, it goes in needs or the intake. Define a hard word by rewriting it ("linking a story that returns on later days", not "sagas").

## Steps
1. Read the owner's words and the plan line the card comes from. Write the why in the owner's terms.
2. Draft the card words. Group the steps by output.
3. Lint (free, writes nothing):
   `cd knowledge_pipeline/.ledger && node cp.mjs lint --title "..." --why "..." --step "..." --acceptance "..."`
   Fix everything it names. It exits 0 only when the words are plain.
4. MM3 intake check (hosted `mm3` tool, card words only, about 2 cents). Write the card words to `knowledge_pipeline/runs-live/card-intake.txt` (title, why, steps, acceptance). Send `kit/live/card_intake_mm3.yaml` through `class -` with `project` set to `/workspace/knowledge_pipeline` (the `where:` path must sit inside the project). Read the answer: `clean` must pass (no ids, files, dates), `readable` and `measurable` should pass, and `route` should say file. A question marked unsure is a prompt to rewrite that wording; rewrite once and run again. If it is still unsure or failing, give the card to the owner as written, naming the question. Record the MM3 id and its result. PROVISIONAL: the pass line is not yet calibrated (first runs: MM3-0015, then MM3-0016 after a rewrite; questions 3 and 5 stayed unsure at 0.34 and 0.53 on a card a person finds plain), so treat unsure as a flag for a human look, not a block, until five cards have been checked.
4b. If a card you filed has failed, write a fail review first (methods/fail-review.md).
5. File it: `node cp.mjs add <id> --title ... --why ... --step ... --acceptance ... --needs <card> --file <path> --intake MM3-<run>:pass --stage ... --domain ... --capability ... --goal ... --who <you>`.
6. Fixing an open card: `node cp.mjs reword <id> "<reason>" ...` (same flags). Steps and acceptance can be reworded only before the first start. Finished cards are never reworded.


## Group before you file (owner, 2026-12-12)
A card is never filed alone. Before filing, list the cards that share one context and file them as a lane:
- **Lane = one stage and capability** (the board groups cards by Stage, then Capability; set `--stage --domain --capability --goal` on every card). Cards in a lane share the same data, files and vocabulary, so one agent loads that context once and works the lane in order.
- **Order the lane by what each card produces.** The next card needs the previous card's output; say so in words in the card ("waits for: ..." comes from `--needs`).
- **Steps follow the content, not a habit.** Count the outputs the card produces: that is the step count (2 to 4). If every card you write has three steps, you are splitting by verb. A card that is really a lane of outputs becomes several cards.
- **Cards in different lanes do not share steps.** Never fold a second capability into a card to save a card.

## Acceptance reads alone (owner, 2026-12-12)
A person must be able to mark each line pass or fail without opening another card or file, and without a glossary.
- No term that needs defining: write "2 times the margin of error", not "2 SE"; "stories the reader has never seen", not "sealed slice"; "a reader that always guesses the most common topic", not "baseline".
- One printed number or yes/no fact per line, with what it is out of ("80 of every 100").
- The bar's numbers are copied from the plan, not changed. A bar for a card that has started is never reworded; rebook the card instead (`drop`, then `add` with the same numbers, saying so in the note).
- Do not point at another card: if line 2 only makes sense after line 1, they are one test or two steps.

## Close-out
After the work, the verdict comes from a different agent against each criterion in its own words, with the run's saved output as evidence. Criteria written this way can be replayed by MM3 over that output.

## Do not add
No summary or background field, no glossary file, no fixed step count, no second copy of the plan in the card.

Terms: a **card** is one task line in the ledger. **MM3** is the yes/no review tool (the hosted `mm3` MCP tool; card text only).
