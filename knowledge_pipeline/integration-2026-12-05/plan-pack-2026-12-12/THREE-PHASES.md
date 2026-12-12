# Three phases: from today's state to a working knowledge pipeline (draft 2026-12-12)

Owner's words (2026-12-12): use Fable to follow the path of the details so the knowledge pipeline works as the intended target. The working World News run showed a lot can be done without BitMob models; BitMob models then fill the gaps we do not have, without a very big list or more data capture. Several streams of progress are running and need one path. Get the current state defined accurately with a Haiku storm and MM3, find the elements of improvement, then a detailed strategy, not a generic "make it better". Three phases, token-conscious, captain pattern (one agent reads the context, forks across sub-agents). Four competing Sonnets refine the result.

Fixed rules: CLAUDE.md (CPU, local, non-agentic, no article text to hosted services, no human raters, owner-only list). The World Engine and Clef work is reference only; World News is used here as the owner asked, as the working reference for what the tools alone can do.

## Token pattern (all phases)
- One shared pack per phase in this folder. A captain loads it once, then forks crew that inherit the cache. Nobody re-reads the raw ledger.
- Workers write one file each; the main session reads summaries and spot-checks the lines it needs.
- Haiku for look-ups and fact checks, Sonnet for breakdowns, Fable once for the strategy (opt-in, named by the owner), MM3 where a verdict is cheaper than an agent. Context7 for any library behaviour claim (one query per claim, recorded).

## Phase 1: Define the current state (Haiku storm + MM3, one captain)
Question: what does each of the seven stages do today, with which tools and which BitMob models, what has been measured against outside truth, and where are the gaps. And what is every active stream?
- Pack: foundation-map.md (2026-12-05, stale by a week; each claim re-checked), NORTHSTAR.md, the Fable plan and engine-bitmob-breakdown-2026-12-08.md (28 aspects: 5 addressed, 10 partly, 13 not), playbook 15 (BitMob stack), the newest windows (runs-e2e-108 passes Q43 69/69; w102 incomplete), the World News page and its data, MERGED.md.
- Crew (Haiku, forks of the captain): one per stage (7) answering the same five questions: what runs, tool or BitMob model, last real run and its numbers, outside-truth score or "never measured", gap; plus one for the World News page (what it shows, what feeds it, what it does without BitMob models); plus one for active streams (viewer pages, ledger tool, live windows, topic reader and T275, BitMob heads, contract) with owner, status, which stage each serves, and overlaps.
- MM3 (main session, hosted, plan and code text only): one `class` per stage, "does this stage meet its own goal on the evidence shown", cited by id.
- Output: STATE.md, a table per stage with a receipt (ledger line, file:line or MM3 id) on every cell; STREAMS.md; GAPS.md (each gap: stage, what is missing, what a BitMob model or a tool would replace, size guess).
- Pass line (before the run): at least 5 gaps not already covered by T274 to T283; every cell has a receipt; a blind Haiku finds at most 10 percent of sampled receipts wrong. Prediction: the World News run does at least stages Read, Extract and Connect with tools alone; Understand and Decision are where BitMob fills the gaps. A miss if the data says otherwise.
- Cost: low (about 10 Haiku, one captain, 7 to 10 MM3 runs, a few cents).

## Phase 2: One strategy (Fable)
- Input: STATE.md, STREAMS.md, GAPS.md, the ten cards, MERGED.md. One Fable agent follows the path stage by stage, trying each tool-only result and each BitMob model against the intended target, and writes the forward path: which gaps a tool closes, which need a BitMob model and what it must learn from (no big lists, no new capture where a rule or a public set will do), order, baselines, pass lines that can fail, owner-only items, and which streams merge or stop.
- Output: STRATEGY.md in three waves, with the cards each wave files.
- Cost: medium to high (one Fable agent, priced above Opus; read-only; about 150 to 250 thousand tokens). Flagged here, run once.

## Phase 3: Four competing Sonnets refine, then file
- Four Sonnets, same pack and STRATEGY.md, different charters: (1) cost and tokens, (2) measurement and outside truth, (3) sequencing and dependencies across streams, (4) simplest path: what to delete or not build. Each returns a refined path as ledger-ready rows.
- Merge rule: keep a step when 3 of 4 match by action; dissent recorded. Blind Haiku checks every cited line. MM3 `class` on the merged path. Then file the cards in waves, with the existing ten folded in or replaced.
- Execution uses the captain pattern per wave: one captain reads the wave's pack once and forks the workers.
- Cost: medium (four Sonnets about 80 thousand tokens each).

## Decision points for the owner
After Phase 1 (is the current state right), after Phase 2 (is the strategy the direction), after Phase 3 (file the waves). Open from before: how SEAL-A is used (default: held, locked).
