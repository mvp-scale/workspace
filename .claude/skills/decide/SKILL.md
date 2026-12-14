---
name: decide
description: Use when work is blocked on a "needs you" item. Settles it with a 1-3-1 consensus team, data and local MM3 instead of asking the owner, unless the owner has to look at something or the item is behind a hard gate.
---
# Decide (1-3-1 + consensus + data + MM3)

Authority: owner words in research ledger D60; earlier 1-3-1 rule (memory feedback_131_when_stuck).

## 0. Owner standing yes (research D61)
A recommendation with consensus that is goal-aligned, good practice, small in blast radius and backed by evidence is a yes: act on it, record it, do not ask for sign-off. Check recorded standing approvals first (research ledger). Bring the owner only blast-radius concerns, said plainly.

## 1. Sort the item
- VIEW: only the owner's eyes can answer (look at a page, wording as read). Prepare the thing to look at; do not decide.
- GATE: never decided by the team: spending money or hosted calls; local GPU; deleting or overwriting data; git commit, push or publishing; human raters; sending article text to any hosted service; any change to live pipeline code or the live engine (except a fix under the standing rule in CLAUDE.md); editing the owner's own files (00.1); contract release; lowering or moving a bar after results are seen.
- DECIDE: everything else.

## 2. 1-3-1, per DECIDE item
One blocker (what it really is, with ledger lines or files), three solutions that serve the goal, one recommendation. Each recommendation states: evidence (file + command), what it unblocks, how it is undone, and the check that would prove it wrong.

## 3. Consensus (rule fixed before any vote)
Three voters, independent (they do not read each other), different lenses: goal, measurement, risk and reuse.
- 3 of 3: adopt as PROVISIONAL.
- 2 of 3: adopt as PROVISIONAL if undoable on our files; print the dissent on the review sheet. If the dissent names a recorded rule the option breaks, open that rule; if it is broken, drop the option.
- No two agree: one retry with the missing fact added. Still none: park and put it on the review sheet.
"Same option" means the same action, not the same words; the tally states how each vote was matched.
- A pass bar is adopted only if it is already on record, or is written before the new arm is run and is not derived from a partial pipeline (research L2446). Failed rounds stay failed.

## 4. Checks
A blind Haiku opens the files behind each adopted recommendation's factual claims. Local MM3 only (tools/mm3local), per-question answers on short pinned excerpts; it checks facts, never picks the option, never counts as a fourth voter. Disagreement is recorded as a split; an adopted item with a failed fact goes back for the one retry.

## 5. Record
One research-ledger note per decision, starting `DECISION-LAYER Q..`: choice, vote, dissent, evidence, undo step, PROVISIONAL. D-numbers are for the owner's words only. Keep one short sheet of what was decided; no sign-off asked.

## 6. Act and learn
Release only the queue items the decision covers; predict before each run, score after. Fails twice: stop that item and report.
