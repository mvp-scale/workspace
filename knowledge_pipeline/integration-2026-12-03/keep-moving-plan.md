# Keep-moving plan (reviewed 2026-12-04: two Opus planners, one Opus reviewer, Haiku fact pack)

Verdicts below are the reviewer's reading unless a ledger id is given. Planner MM3 runs MM3-0887 to 0890 (local Clef) all failed or split.

## What the review changed
- Engine rounds belong in the World Engine ledger (`ledger/ledger.jsonl`, `node tools/ledger.mjs`), per CLAUDE.md. It had no entry after 2026-11-12; the later router results sit only in the research ledger.
- A router setting already inside tolerance (d) exists: "no" answers only, worst output 0.814, 39.1% of questions (research L2457). Caveats: CPU read title and teaser, Clef the full text; one setting of three; not replicated.
- Router use needs no engine change in code (unsure keys keep Clef's answer); putting it live is a pipeline change that needs a yes.
- Clef two-step screen (F-0109, unproven): 4.98 attribute requests per story instead of 17, 99.3% identical reading sets on 147 stories, speed bar failed; not wired in.
- queue.sqlite has publish dates for all rows but body text for 10,671 of 73,781; the Clef-read stories give only 7 days with 20 or more, too few for daily rates per question.
- T173 is not settled; T172 and T174 are closed.

## Queue
1. Whole Clef requests the router removes per story (RUNNING: t215b_calls_saved.py, prediction R-0226 on T-0009).
2. Which outputs and questions drive the drift of the failing setting (1.501). No inside/outside totals shown before the owner picks a rule.
3. Engine Step 3 (S-0003) under the no-human-raters rule: which of the 16 keys have a public scoring set (see C-0011).
4. CPU reader on the full article text, same router settings, same tolerance (d), no new bar.

Later: sighting-store rehearsal on copies (I7/I8); grouping fix only if a, b and c are all scored against one pre-registered bar (T180 is an open owner ask); flow pictures after T179 asks 1 and 5; fwd4 repeat census.
Dropped: "Clef's spread per unit" (repeats D-0004); I10b checker. Parked: ledger switch-over rounds until the ledger-shape decision; I1b successor until row choice is pre-registered.

## Owner questions (open-ended)
1. What should the CPU reader be judged on (per story, daily rates, something else), and does the Step 1 tolerance still express it?
2. Engine Step 3 wants a reference set and human raters are banned: for questions with no public dataset, what should count as truth?
3. Knowledge page: what should you see first and where is the flow off? What should a sub-concept be?
4. Ledger shape and north-star words, in your own words. Yes/no: apply the I3a patch; let this session close T184.
5. GPU on the 5090: an owner grant (L2752) allows jobs up to 1 hour, later notes list GPU as needing a yes. Which holds?
Also open: T180, T178, T176, T177.

## Loop rule
Handle a new owner answer; else start the top free item (prediction first, <= 1 h, PID stop); when it ends, one Haiku check and one local MM3 run; at most 2 tries then park; no re-ask within 24 h; queue empty: one batched NEEDS YOU.
