# Path forward: a ledger that keeps moving, and a news page that shows the tool working

Owner ask (2026-12-13, ledger T303 note L4495): the ledger is not moving; design the path to update world news so it shows the tool working against what we have now; use the gaps in the story, engine and the rest to keep the ledger looping toward the gaps; get the process working so every part improves quickly, not one part narrowly.

## Why the ledger stopped
1. Nothing was startable. The three ready cards each wait on something: T303 on the sketch, T292 on a data path, T277 on the owner's deferral.
2. The world news page is a snapshot built on 2026-12-07, and health reads "console not answering". So nothing visible moves even when the ledger does.
3. Work was one card at a time, so one open owner question stops the whole line.

## The fix in one line
Make the gaps the queue. GAPS.md lists 31 gaps by stage; 27 are open. Each tick takes the next open gap, rotating across all seven stages, and anything that needs the owner goes on one batched list that the loop skips past.

## What you will see
One page, built on the existing world news and simulation pages (no live pipeline change). One row per stage, two columns:

| Stage | World news today | The tool working, one story |
|---|---|---|
| each of the seven | the counts and times the page shows now (built 12-07) | what this stage did with one streamed story, how we know it worked, and a tag: working, not working, never measured |

Under the rows is the fix list: every open gap for that stage, its card, and the ledger line that last moved it. A refresh script rebuilds the page from the ledger and GAPS.md, so the page moves when the ledger moves. A world tally change clicks back to the sentences that caused it. This is card T303.

## The loop (each tick)
1. Run `scripts/gap-loop/next_gap.py`. It returns one open gap per stage, smallest first, and the owner batch.
2. Take the stage worked least recently. File its card with the card-intake skill, add the card to `scripts/gap-loop/gap_cards.json` under its gap id, write the prediction in the ledger, run, score. After every verdict run `python3 scripts/gap-loop/build_loop_panel.py` so the world news page (the gap loop panel) shows the new result.
3. A different agent checks the numbers (blind Haiku). Pass: the gap row and the page tag change, with the ledger line as receipt. Fail: write the fail review (`methods/fail-review.md`); its "next card" becomes the next pick.
4. Needs the owner (live code, contract, download, GPU, sealed spend)? Add it to the owner batch and take the next gap. Never wait on it.
5. Never two ticks in a row on one stage while another stage has an open gap. That is how we stop focusing too narrowly.

## First wave (one per stage, none needs the owner to measure)
Read G2 language check and Read score row. Understand G3 attach the built-but-unattached readers. Extract G9 why 382 of 4,893 quotes misalign. Connect G12 score contradictions. Knowledge G18 ladder ties. World state G20 freshness and coverage per window. Decision G22 latency against the 300/600 ms bars. All G25 why the console does not answer and no full window since 12-08.
Measuring costs the owner nothing. Fixing live code does, so each fix is proposed as a small before/after on the frozen 230-story replay and queued in the owner batch.

## The one decision for the owner
May the loop apply a fix to live code when it (a) leaves the 230-story replay identical except where the gap is, and (b) improves the gap's score past its pre-written bar? Today every such fix waits for you, which is part of why the ledger stalls. Recommendation: yes for a copy of the code, then you apply the winner; or yes outright for fixes that pass both checks.
