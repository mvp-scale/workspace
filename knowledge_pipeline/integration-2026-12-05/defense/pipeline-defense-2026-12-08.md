# Defense of the nine pages: why each exists, what it decides, how to read it, and the gaps found (2026-12-08)

Owner words L4020: defend the value, say what decisions can be made, say how someone quickly sees whether the pipeline works, find gaps with evidence, change no code. Gap hunt: nine Haiku [H2] readers, one per page, each with local MM3 (Clef, tools/mm3local, one quick class request each; every run id shows as MM3-0001 because each page is its own MM3 project folder under /workspace/_remove/defense/<page>/). Detail per page: `gaps-<page>.md` in this folder. Nothing was edited.

## A. Is the knowledge pipeline working? Read in 60 seconds, in this order
| Step | Page | What to look at | Reads today (live data, 2026-12-08) | Means |
|---|---|---|---|---|
| 1 | Story | the seven stage rows | 17 of 24 chain steps ran; 0 of 7 stages have every measured gate passing; Read and World state run no step | the chain runs end to end but is proven nowhere |
| 2 | Quality | the four tiles, then the outside-truth hook | 23 of 42 read gates pass (Q36 unsure, not counted); 7 never read; outside-truth gates 2 of 4 read pass; run-time gates 7 of 20 | the contract is mostly unproven; the two outside-truth misses are the engine's honest problem |
| 3 | Engine | build loop strip, then the 11 BitMob model rows | Frame 2 of 2 ... Ship 0 of 1; 0 of 11 models adopted; 1 of 11 has any outside-truth mention | models are trained and scored against the teacher, none shipped |
| 4 | World news | latest window tiles | window 107: 54 items, median 368 ms (budget 300), slowest tenth 882 ms (budget 600) | speed is over budget at both points |
| 5 | Work | In progress and Needs you tiles | needs you 0; in progress 3 | nothing is blocked on the owner |
Working means: Story row steps running, Quality gates passing against outside truth, Engine marks Adopted, World news inside budget. Today only the first is true; the rest are red or empty, and the pages say so instead of hiding it.

## B. The value of each page, the decision it supports, and the gaps with evidence
(Original definition = the shell subtitle shown before the redesign, plus the page job the three voters set at L3848.)

| Page | Why it exists (original definition to now) | Decision a reader can make from the front | Gaps found with evidence |
|---|---|---|---|
| Story | north star sentence to 'which of the seven stages is live and its biggest gap' | which stage to work on next | no marker for the live stage; 'Running now' and the Pulse card are gone from Story; Needs you hides 4 rule types with no count; Next up lost the first task's why (gaps-story.md G1 to G7, MM3 split on several) |
| Engine | 'What the CPU engine can extract, how far it has come, and what we tried' to 'how the BitMob models are built and how the chain runs them' | is any BitMob model ready to adopt, and what is unproven | memory and CPU-only hardware promised a front line (brief 1.3), none built, only 'load seconds: not served yet'; some older-only glossary terms show on the front (gaps-engine.md 1 and 3) |
| Live | 'What is running now, where, and what finished' | is anything running, stuck or failing | the 'Running now' tile still counts poller, sweep and improvement-loop (viewer.html:266 filters only `health`) although the decision was to count real jobs only; Cost, Where and Succeeded-if columns, the 14-day strip and the task link live only in the older fold; the automatic-retries chip was never built (gaps-live.md G1, G3 to G5) |
| Map | 'Stage, domain, capability. Each square is a task' to 'where each task sits' | which capability is explored and which conquered | the page job on the page ('explored and conquered') is not the decided job ('where each task sits by stage and capability'); the hook mixes two bases (dropped tasks counted in one term only); tier hover and dropped ids not shown (gaps-map.md G1 to G3) |
| Work | 'N live tasks in K stages ... P of N passed' to 'what needs me or is blocked' | which tasks need the owner, which are stuck | 'how much work is unplaced, by stage' has no new place (gaps-work.md 1) |
| Training | tab held the consumer training record to 'which trained models run in the chain and have they been proven' | whether to trust a model, what scored against what | the front names no chain model (0 of 9 live steps appear in the front code); its only proof figure counts the older model list, not the live chain (the page says so); three decided moves not built; the one hook answers an older-consumer question (gaps-training.md 1 to 4). I checked: the Training front function names only one chain step word; the string 'Counts the older model list' is in it |
| Quality | 'Quality going in and coming out of each stage. A hollow square is not measured yet' to 'which stages pass their gates against what truth' | which stage to prove next, which gate misses | the headline tile counts all gates together (the build and run-time split was decided but the headline is not split); gate age (13 passes 34 to 38 days old) not on the front; the older fold still shows the old mixed KPI and a heat bar that divides by measured gates only (gaps-quality.md 1, 2, 4) |
| Rules | 'What the ledger rules caught, and what is still defective' to 'which ledger writing rules are broken' | whether the ledger is written properly, which rule could become strict | the page job drifted to 'which rules could become strict'; 'which rule is broken' has no front answer, it is in a closed fold (gaps-rules.md 1 and 3) |
| World news | 'The run-time side of the pipeline: windows run, counts, latency, what is running. Not the training engine' to 'what did the chain do with the latest window' | is the chain inside its speed budget | the window table lost the 'unplaced' column and the step table lost kind and gate letter (both kept in the older fold); the 'window 103 ran, no run record' note was not built (gaps-ops.md 1 to 3) |

## C. The finding that repeats on eight of nine pages
The OLD side-panel subtitle is still printed under every page title (viewer.html: the `sub` object near line 1100 and the title code), above the new 'This page answers' line. They disagree on Engine, Quality, Rules, Map, Work, Live and World news, and Story shows the north-star sentence instead of its job; only Training has no subtitle. I saw it myself: the Engine screenshot taken in Chrome shows 'What the CPU engine can extract, how far it has come, and what we tried.' above 'This page answers: how the BitMob models are built...'. This breaks two owner rules at once: one job per page and no text repeated. It is the single cheapest fix: the subtitle text for each page should become its decided job sentence (a one-line change per page in one object; NOT made here because the owner said change no code).

## D. What the gap hunt says about the consolidation
- Real losses are few. Almost everything the old pages showed is still reachable in an 'Older <tab> record' fold (1,118 of 1,118 text units on eight tabs plus 93 of 93 on Story, gap-check-viewer-2026-12-08.md); the gaps are mostly items the brief decided to bring to the front and the build did not, plus wording that drifted from the decided jobs.
- Three gaps are about the engine itself, not wording: Training does not name which trained model runs where; Engine has no memory or hardware line; Live counts services as 'running jobs'.
- Method limits, stated: each reader was Haiku; MM3 split with its reader on several items (the reader's own reading of the code won where the code was explicit; splits are listed in each gaps file); MM3 scores were read as the chance of 'yes', which the tool does not confirm; one reader found its dry-run counted 12 questions against 11 numbered.
- Not done: no page, number or code was changed; the proposed fixes need the owner's yes only for scope, none touches the contract or live pipeline code.

## E. Proposed fixes, cheapest and most valuable first (not started)
1. Replace the eight old subtitles with the decided job sentences (removes the repeated text).
2. Live: count real jobs only in 'Running now' (exclude services) as L3 decided.
3. Training: name the nine live chain models on the front with their score and what it was measured against; make the proof figure count the live chain.
4. Map and Rules: put the decided job sentences on the page (they drifted).
5. Quality: split the headline tile into build-loop and run-time; show gate age.
6. Work: unplaced-work count by stage. Engine: the memory and hardware line (needs a measured memory figure; none exists, say 'not measured').
