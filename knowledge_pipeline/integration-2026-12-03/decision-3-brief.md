# Decision 3 brief: what must a CPU reading match to be accepted?

Written 2026-12-04. Research ledger lines are `L####` (`knowledge_pipeline/.ledger/ledger.jsonl`); `F-` and `D-` ids are in the World Engine ledger (`node tools/ledger.mjs show <id>`). Nothing here sets a bar.

## What is being decided
Today Clef (the GPU model) answers 328 questions about each story, and the World Engine computes its outputs from those answers. A CPU reader would answer some or all of them. Decision 3 is how we judge whether that is good enough:

1. **Unit:** the engine's computed outputs over many stories, daily rates, or each story's own reading.
2. **Pass rule:** which measure, and how close.
3. **Missing answers:** whether the engine may change so it can run when a question is left unanswered. Today the engine code raises an error on a missing key (`probes/world-engine/classify.py` lines 64, 70, 114; recon receipt jp5). That is an engine change and needs your yes.

## Words used
- **Engine output:** one of the 180 numbers the World Engine computes in this test.
- **Drift / multiple of tolerance:** how far an output moves from its all-Clef value, divided by the allowed amount. 1 or less is inside.
- **Wording:** one of three ways of phrasing the same questions to Clef.
- **CPU router:** a CPU model answers a question when it is sure and sends the rest to Clef.
- **True-positive rate / false positives:** the share of real "yes" answers the reader catches / the share of real "no" answers it wrongly calls "yes".

## The yardstick already recorded
- **Tolerance (d)** (D-0004): for each engine output, how much Clef differs from itself when its question wording changes (median over three wording pairs), never below the engine's own run-to-run noise. A reader passes only if the worst output is at 1 or less.
- **Per-question target** (F-0020): if every question is read with the same error rates, tolerance (d) is met at a true-positive rate of 0.95 with false positives up to 0.0025. It also passes at 0.9 with false positives of 0.001. At 0.9 and 0.0025 it fails narrowly (1.0004); at 0.8 and 0.005 it fails (1.7 times).

## Where readers stand (880 stories, 180 engine outputs)
| Reader | Outputs inside tolerance | Worst output, as a multiple of tolerance | Questions answered by CPU | Passes? | Source |
|---|---|---|---|---|---|
| CPU router (answers when sure, rest from Clef) | 66.7% | 1.50 | 65.1% | no | L2457, L2568 |
| CPU router, "no" answers only | 100% | 0.81 | 39.1% | yes (one run) | L2457 |
| Clef, one wording against another (wording 0 vs 1) | 81.1% | 1.71 | none | no | L2566 |
| All CPU, unsure questions set to "no" | 13.3% | not quoted (median 2.27) | all | no | L2566 |

## What these numbers do not tell you
- They measure agreement with Clef, not whether either reading is true.
- The CPU reader saw title and teaser; Clef saw the article text (L2568).
- The 95% interval on 66.7% is wide and rough: 44.3 to 95.9, from only 38 re-draws of the stories (L2566).
- Clef compared with itself (wording 0 against wording 1) also misses the worst-output rule (1.71).
- The "no answers only" pass is one setting among several tried on the same 880 stories. A close neighbour just fails (1.003, L2457). The later replication covered the router only, not this setting (L2566).
- An earlier version of the router did not use the CPU tools, and a bar set on that partial pipeline was withdrawn (L2446). Round I4, which adds the tools, has no start or result in the ledger.
- The "no answers only" pass saves GPU questions only if skipped questions actually shorten Clef's work. I have not measured the time saved.
- I found no recorded tolerance for per-story readings or for daily rates as such. Either would need to be measured before it could be a bar.

## Questions, in your own words
1. What do you need the World Engine's CPU reading to get right: its computed outputs, daily rates, individual stories, or something else?
2. How different from Clef may it be before you would not use it? Should the worst single output decide, or something else? Is Clef itself the right reference?
3. Is a partial result useful to you (CPU answers some questions, Clef the rest), and if so what saving makes it worth it?
4. May the engine be changed to run with unanswered questions?

## What happens after
I write your answer into the ledger as your words, add the CPU tool test as a new script (needs your yes for that script), predict, run it on the 880 stories, and report against your rule.
