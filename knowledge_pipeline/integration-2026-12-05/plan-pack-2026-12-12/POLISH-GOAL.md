# Polish goal (one page at a time)

Same layout. Make the page focused and accurate. Not a redesign.

## The test (a different agent runs it)
1. The page's headline and each "what just happened" line tell the same story as the raw ledger lines they come from (read them with `node cp.mjs`, not through the page). Any line the ledger does not support fails.
1b. The page does not contradict itself (for example "0 steps running" beside "all checks pass"). Each contradiction is listed as a finding.
2. Every time reads "x ago", never a date.
3. Nothing says passed or done unless the ledger says so; no data shows "not measured", never 0.
4. One click from the page shows the final information; no second click inside the panel.

## How
- Edit `knowledge_pipeline/.ledger/viewer.html` in place, small edits, before-copy first. Never `git checkout` it.
- Look at it in Chrome before saying done. No commit, no push.
- Done: three-line before and after note to the owner, then wait for a yes.

Pages in order: Story, Engine, Live, Map, Work, Training, Quality, Rules.
