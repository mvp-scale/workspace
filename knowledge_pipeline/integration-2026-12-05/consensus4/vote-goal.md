# Vote 1 of 3, lens GOAL ALIGNMENT. Session [S3] (letter from system prompt, digit from configured default, not confirmed live)

## Choice: C (keep T152 to T155 parked; finish migration and consolidation), with one trim: do only the parts that are not owner-only.

## Why this serves the recorded goal
- CLAUDE.md Goal: bring the seven-stage pipeline in as the decision system. GO.md line 3 of the STATUS block says the goal is "Convert only: no new areas. BitMob consolidation is round two" (GO.md "Goal" section).
- D70 (ledger L3345, owner): "This is not the time to worry about the future state problem if you haven't built the strong foundation." D72 (L3360): contract v2 is "the new method"; bring in "all of our tools and techniques".
- Owner on T153 hold, verbatim (L3699, answer 3): "I'd hold off until we can get one completed transformage. We gotta make sure the migration works." Window 107 ran (54 items, 27.7 min) but GO.md STATUS still lists timing over budget (p50 368 vs 300, p90 882 vs 600), 41 LOST items, 12 never-read gates and a ratchet regression. "One migration works" is not yet shown.
- T153 to T155 are new capability: P4 adds inputs, P6 grows the ontology (L2541, L2543). That is the "future state" frame D70 rejected. They are also not startable by their own notes: T153 needs T152 (L2541), and T152 is blocked on a truth set (L3308: head agrees with human labels on 0.424 vs bar 0.90; L3306: 3 of 3 voters wait). L2549 adds MN-DS yes and an unauthorised Wikidata download. T155 needs 10,000 articles (230 on the bench, L2551) and an owner promotion rule.

## Fit with the owner's direction today
- "Movement, no ceremony, nothing lost" (L3909, L3916, L3917): C has work that needs no yes. Ledger merge plan section 5, line 101: "phases 0 and 2 can run now". Phase 0 is already committed (62089bb). Phase 2 (ledger-index.jsonl, derived, never written into the ledger, plan line 97) is not owner-only. Phase 5 follows it.
- "Nothing lost": the 41 LOST items kept in folds (GO.md OPEN item 5) get a restore-or-retire line each.
- "In accordance with the Fable plan and consolidation plan": Fable plan puts measurement and consolidation first (fable-migration-plan.md line 65, M0 to M3 first, M12 last, proposals only) and fable-what-paused.md shows the plan was derailed before by building new capability ahead of foundations. The consolidation plan (ledger-merge-plan, recommendation C) is the one the owner asked to be followed.

## What it unblocks
Phase 2 index then Phase 5 old-concept import; honest gate readings (12 never-read gates); a clean base for T153 to T155 later, and a contract v2.1 package ready for the owner to release.

## How it is undone
Phase 2: delete ledger-index.jsonl (plan line 97). Contract and v2.1 drafts: files only, unreleased, git checkout. Fold changes: git checkout of viewer files.

## Check that would prove it wrong
If T154 turns out to have no real dependency left (L2550 says it "could start after T150"; T150 passed, L2594; a sighting store exists, T195) and the owner says stopping is again a dark pattern, then B (T154 only) beats C. Also wrong if phase 2 fails its bar (blind Haiku 45 of 50 rows agree, plan line 97): then fall back to the plain ledger.

## First concrete step
Ledger prediction and pass line, then ledger merge Phase 2: build ledger-index.jsonl for all lines of ledger.jsonl on a copy, pass if it covers every line, the ledger sha256 is unchanged, and a blind Haiku agrees with 45 of 50 sampled rows. In parallel, no-yes items: restore-or-retire list for the 41 LOST items, and the ratchet regression and window 107 timing readings. Contract A7 to A13 and v2.1: draft only, no release.

## Options rejected, strongest reason each
- A: breaks D70 and the owner's hold (L3699 answer 3); T153 cannot start while T152 has no truth set (L3308), and it means new agent waves with cost the owner has not confirmed (GO.md COST RULE).
- B: closest rival. T154 alone has a nearly met dependency (L2550) but its own record says "needs T153" (L2542), the journal is a "hidden build" (L2550), and it adds Connect-stage capability before migration gaps are closed. Pick it only if C's work runs dry.
- D: nothing found in the files that beats C.

## Recorded rule C would break
None. It keeps GO.md "start no agent wave" and the owner-only list. The only grey area: Phase 1 (cp.mjs and engine.mjs change) stays untouched until the owner says yes.
