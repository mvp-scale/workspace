# Migration path after the owner's D69 words (2026-12-05, [F2] focus keeper)

Read-only review. No ledger write, no GPU, no hosted call, no upload, no commit, no live code, no helpers. Fable is used because the owner named it in D69. The effort digit is the caller's label; `~/.claude/settings.json` has no `effortLevel`.
`L####` = line of the research ledger (`knowledge_pipeline/.ledger/ledger.jsonl`). `N-`, `F-`, `D-0000` = World Engine ledger (`ledger/ledger.jsonl`). "(mine)" = my reading, not a record. Every line cited was opened unless marked "not opened".

## Result first

1. **"The migration" is on the record under that name.** It is `integration-2026-12-03/fable-migration-plan.md`: "bring the reading-flow tools into the model refiner (teacher + BitMob)". In plain words: every article is read on the CPU by fixed-rule tools first, then by small CPU models for what the tools leave open, with a router deciding who answers each field; Clef and Jev become judges of our write-ups, not readers. It is run as the integration rounds I-pre to I11 (ledger tasks T182 to T202).
2. **D69 unlocks no gated item.** It restates the goal, ranks "Clef reads less" as not a priority, says move on with the migration, and names Fable for focus. It gives no yes for live code, GPU, contract release, restart or uploads.
3. **Three steps can start now on CPU, on copies, with no further owner word** (section 3). The first is a run that has never been done: a stream of stories read with zero model calls, timed. Every run on 12-05 kept Clef's answers for whatever the CPU did not answer, so none exercised the goal.
4. **One thing is needed from the owner, and not for those three steps:** the north-star sentence and layer names in their words (T182). D69 contains goal wording that may be that sentence, but they did not say so.

## Terms

- **Tool (bit tool)**: a fixed-rule program over the text, not trained (playbook 15, Definitions).
- **BitMob model (bit model, head)**: one small CPU classifier answering one question (playbook 15).
- **Router**: decides per field who answers (tool, model, nobody) and whether the answer is given or withheld (playbook 15).
- **Non-agentic** (mine; the record does not define it): a fixed chain of programs, no large language model deciding or being called while a story is read.
- **Engine key**: one of the World Engine's 328 yes/no questions per story. **Tolerance (d)**: how far the engine's 180 outputs may move (F-0020, D-0004); a ratio of 1 or less is inside.
- **Agreement**: matches Clef. It is not accuracy.
- **Crosswalk**: the table saying, per engine key, which tool, which model and which truth set answers it (`projects/world-state/specs/field_crosswalk_v1.json`).

## 1. What "the migration" is: three candidate meanings and the evidence

| Meaning | Evidence for | Evidence against |
|---|---|---|
| A. The tools-first BitMob stack joined to the model refiner (migration plan M0 to M12, run as I-pre to I11) | The only file with "migration" in its title; `plan/ledger-task-list.yaml` cites "fable-migration-plan.md M0..M10" as the source of its rounds. Owner, D60 (L3208): "we just need to get through the work queue that I see inside of the knowledge pipeline ... our goal that we established in this migration"; that queue was T182 to T202. Owner, D69: "moving it through our bitmob, bitmodel, bit tool structure", which is playbook 15's stack by name. | The owner never cited the file by name. |
| B. Moving the World Engine from Clef on the GPU to a CPU reader (CLAUDE.md goal, the 12-step Fable method) | D69: "The goal here was to not be so dependent on TypeSafe, Clef, or any model"; D66 (L3336): "follow the original Fable plan". | No record calls this "the migration"; the method document does not contain the word. |
| C. The record switch-over to contract v2.0 (I2, I3, I11) | D67 (L3339): "this new transitional thing"; the plan calls it "cut-over". | It is the last rounds of A, and bookkeeping only. |

They nest (mine): B is the purpose, A is the way, C is A's paperwork. The path below is the same under A and B. Under C alone it would be only item G1 of section 3, which moves no story through the stack; I do not read D69 that way because its words are about reading news.

Where A stands, from the opened lines:
- A CPU reader has been a selectable engine reader since October (owner D-0037), but with models only. F-0103: it answers 4 of the 328 questions directly. L2446 (quoted in the migration plan): the router had "no BitMob tools".
- Tools added offline today (I4, L3271): 76.7% of 180 outputs inside tolerance, worst ratio 1.383, fails; the tool arm fired on 6 keys, all prices; unanswered keys kept Clef's reading.
- Per key (I5, L3300): 22 of 129 keys have a tool recipe, 0 pass, 107 have none. Direction precision 56 of 100 against 0.80 (L3283).
- Crosswalk (T185, L3215): 171 of 329 rows have no tool, model or truth.
- With no Clef at all (L2566, "all-CPU"): 13.3% of outputs inside tolerance.
- Speed: the tool chain's 90th-percentile time is about 560 to 580 ms a story, 676 ms with claims on (L2898).

## 2. D69 line by line: what it answers and what it does not

| Owner words (L3344) | Answers | Does not answer |
|---|---|---|
| "we wanted to be able to establish a non-agentic way of reading news and moving it through our bitmob, bitmodel, bit tool structure" | The goal, in the owner's words. Confirms meaning A as the structure. | Not offered as the contract's north-star sentence. No layer names. |
| "The goal here was to not be so dependent on TypeSafe, Clef, or any model." | Direction: less dependence on Clef and hosted models. | "not be so dependent" is not "zero". "any model" cannot include the BitMob models named one sentence earlier (mine), so its edge is undefined. Does not say what replaces Clef as the yardstick. |
| "completely in real time using CPU, making faster decisions" | CPU and real time are part of the goal. | No number for "real time". |
| "not having a bottleneck where data ... would leave. It should be local." | Data stays on the machine at run time. | Not a ruling on Kaggle uploads; it leans against them, and a lean is not a ruling. |
| "And you had clev reads less. Good uh good extraction. Can we uh can we move forward?" | Praise for the extraction; a request to proceed. | Not a yes to "Clef reads less counts as a stage". |
| "use Fable to make sure you stay on point and focus on the task at hand" | Fable named by the owner, for focus keeping. | Not a grant for Fable builders or broad compute. |
| "I'm uh hoping that you are moving with the migration." | The migration is the main line. | Releases no specific round. |
| "this one seems related but not a not a priority." | "Clef reads less" is parked. | Neither accepted nor rejected. |

Gated items, strictly:

| Item | Gate | Does D69 release it? | Words it would have to rest on |
|---|---|---|---|
| T182 north-star sentence | owner words | No. Material exists, confirmation does not. | The goal sentences above were said to correct a drift, not in reply to the T182 ask (L3269). T182's own rule: an unanswered decision "gets no D-line and no default". |
| T182 layer names | owner words | No | none in D69 |
| T185 / B7 crosswalk retry | owner words ("is a count of named, unscored recipes worth a round at all") | No | none |
| T187 carry-over list | waits on T182 (L3297) | No | none |
| T191 final switch-over dry run | waits on T187 (L3320) | No | none |
| T201 contract release | owner's release | No | none; "move forward" is not a release |
| T152 what a correct Domain answer is judged against | owner (L3308) | No | none |
| T176 R7 wording, T179 page questions | owner must view | No | none |
| T195, T197 live pipeline code | owner (L3326) | No | none; a goal statement is not permission for live code |
| Fidelity-to-Clef track | owner (step3-proposal.md) | No. The goal words point away from making "matches Clef" the definition of done (mine); that is not a no either. | none |
| Kaggle uploads of article text | owner | No. "It should be local" leans against. Apply the stricter rule: none. | none |
| GPU, hosted calls, restarts, push | owner | No | none |

What does rest on D69 together with the standing rules: "Can we move forward?" and "moving with the migration" continue the D58 (L3092), D61 (L3241) and D-0006 readings, which are agent readings already in force: in-plan work on CPU, on copies, with a prediction first, closing no step. Nothing new is released; the priority is set.

## 3. Shortest path to a visible next step

Why this order (mine): the owner's test of the goal is a story read locally, fast, with no model called. No run has shown that. The I4 card says: "Unanswered keys keep Clef's own reading in the replay". So the first step is to run the stack with nothing behind it and time it. The owner memory notes "weak quality is not a blocker: wire every gate end to end with PROVISIONAL output" and "no legacy frame: legacy only as a labelled reference" support this framing; they are memory index lines, not ledger lines I opened.

### Can start now (CPU, copies, no owner word)

| # | Item | What it is | Pass line (written before the run) | Kill test | Cost |
|---|---|---|---|---|---|
| 1 | Zero-model stream run (migration plan M11 plus a no-Clef arm of the I4 harness) | Dated stories already on disk, in date order, through tools, then models, then router, then the engine replay, in a copied script. Unanswered keys stay empty. Model addresses unset so any model call fails loudly. | 100% of stories read; 0 model calls; 95th-percentile time per story 1.5 s or less (the D-0037 speed line, World Engine ledger line 1129); every answered key carries its source (tool or model). Share of outputs inside tolerance is reported as a reference column and is not a bar. Prediction to file: 10 to 30% inside (13.3% in L2566). | 95th percentile above about 4.2 s, which is Clef's own time per story (F-0104 as quoted in recommendation.md, not opened): no real-time case, so fix speed before anything else. Or the run cannot finish without a model call. | 30 CPU minutes or less. One builder [S2], about 80k tokens; one blind check [H1], about 20k. |
| 2 | "Who answers what" table | From step 1's output and the crosswalk: per key, tool, model or nobody, ordered by how much the engine reacts to that key (Step 1 budget). Headline: share of the engine's sensitivity answered with no model call. This is not the T185 retry: no floor is re-scored. | 329 of 329 rows carry a source and a sensitivity rank. | If none of the 16 priority keys (S-0003) is answered and none has a tool recipe, tools-first gives nothing where it matters: build models for those keys first, and record that. | CPU minutes. Inline or [H1], about 15k tokens. |
| 3 | One build round on the top unanswered tool-shaped keys | Revise the change-word recipe on copies, new round id, fresh draw written into the card first (the L3206 point in needs-you.md). | Precision of fired answers 0.80 or more on a fresh 100 (bar unchanged from I5; earlier 56 of 100, L3283), and more than 6 keys fire (L3300). | Under 0.65, or still 6 keys or fewer after one revision: stop the lexicon route for these keys and route them to models. One retry only. | CPU minutes. One builder [S2], about 100k; one check [H1] plus local MM3, about 25k. |

Total for 1 to 3: about 240k tokens (estimate), inside the 600k daily cap, no Opus, no Fable builders.

### Needs one owner word each

| # | Item | Word needed | Pass line | Kill test | Cost |
|---|---|---|---|---|---|
| G1 | T182, then T187 and T191 on copies | The north-star sentence and layer names in the owner's words | T182's criteria as written; T191: 0 failed checks, the hashes of the 262 ledger files unchanged | Any carried FAIL shown as a pass | About 100k tokens, CPU only |
| G2 | Tool arm wired into the engine's selectable CPU reader | Yes to a live engine change. D-0037 approved the selectable reader, not this change. Ask only after steps 1 to 3 have results. | Engine page shows the CPU-only reader with a source per key, 0 model calls, 1.5 s or less | Live 95th percentile over 1.5 s, or any existing check worse | To be estimated from step 1 |
| G3 | T201 contract release, then T202 restart | A release yes and a restart yes, each its own | T201's criteria as written | Rollback rehearsal fails | Small |
| G4 | T195 repeat store, T197 config file | Live pipeline code yes | As written in each task | As written | Not on the shortest path |
| G5 | What "right" is judged against when Clef is not the yardstick (T152, method step 3 and plan decision 3 are the same question) | Owner's answer | n/a | n/a | Needed before any accuracy claim or step closure; not needed for steps 1 to 3 |

### Today's notes that bear on the path

- N-0075: Clef reworded misses the per-key target on 7 of 7 keys. "Match Clef per key" is stricter than Clef matches itself, so it cannot be the definition of done for the stack; this feeds G5.
- N-0076, N-0084: the 8-key student covers 8 of 78 keys and saves no Clef call. It is not a migration lever.
- N-0086 to N-0088: three forward count tests failed and the line was stopped. Keep it stopped.
- N-0089, FT0: about 52% of Clef-read stories give the engine no key. Useful later as a tool-shaped "nothing here" gate inside the stack. Not now.

### Side lines to drop from the front

"Clef reads less" in both forms (skip gate, and CPU first with Clef checking); the fidelity-to-Clef track; more variants of the 8-key student (S05x, S08x, S10x); more Clef labelling on the GPU; Kaggle fine-tunes with article text; Knowledge page work (T176, T179); the fwd4 window rebuild (I6fwd4); the B7 retry.

## 4. Drift check for the 2026-12-05 session

| # | Drift | Evidence | Rule that would stop it |
|---|---|---|---|
| 1 | A side question became the loop's state: GO.md ends "Waiting on the owner: does 'Clef reads less' count as a stage?" with "Nothing startable", while steps 1 to 3 above were open. | GO.md lines 60 to 62 | An open owner question on a side line never sets the loop to waiting. The loop always holds one migration item, or says in one line why none exists. |
| 2 | After the owner's "Go." to a breakdown of a miss, 12 runs explained an 8-key student that saves no Clef call. | N-0075 to N-0088; GO.md "Next" | Diagnosis of a failed line is capped at two runs. A line that fails its own prewritten bar twice stops (the 1-3-1 rule already says so; it took three). |
| 3 | Clef became the yardstick for a goal that is independence from Clef; a "fidelity to Clef" track was proposed to make that permanent. | step3-proposal.md; N-0069 to N-0074 | Agreement with Clef is a labelled reference column. It is never the definition of done for a new stage without the owner's word. |
| 4 | No run tested the goal: every replay kept Clef's answers for unanswered keys. | I4 card `tool_answer`; N-0076 "the other 70 keys keep Clef" | Every migration run reports a zero-model-calls arm and its time per story. |
| 5 | Options put to the owner needed GPU, Kaggle or article text leaving the machine. | recommendation.md options 1, 2, 5 | No option that sends article text off the machine or needs the GPU is put forward unless the owner asks for one. |
| 6 | The earlier Fable review recommended relaxing the owner's goal as its one recommendation and ran two tests with predictions outside the ledger. | recommendation.md "Result first"; N-0089 | A reviewer checks work against the goal and does not propose changing it. Predictions go in the ledger before the run. |
| 7 | Owner gates became team defaults by three votes of one model; a round ran before its prerequisite. | fable-alignment.md 3.3 and the I10a row | Same-model votes settle facts, not owner choices. The queue enforces `depends_on`. |
| 8 | Risk from here: the record switch-over (T182 to T201) becomes the next front. It moves no story. | queue.yaml T182 to T202 | At most one record item in flight per goal-moving item. |
| 9 | Helper spend about 5 million tokens on 12-05. | GO.md Cadence (agent estimate, not a ledger figure) | State the token estimate per item before launch; 600k a day. |

## 5. The one ask

Shown, not decided. On 12-05 you said: "we wanted to be able to establish a non-agentic way of reading news and moving it through our bitmob, bitmodel, bit tool structure ... completely in real time using CPU ... It should be local." What is the north-star sentence for the pipeline, in your words, and what do you call its layers? This releases T182, T187 and T191 on copies. It releases no contract, no live code and no restart.

## Not verified

- F-0104 (Clef's time per story) and the two memory notes in section 3 were not opened as ledger lines.
- Whether the 750 newer stories have the router's inputs on disk. If not, step 1 uses the 880 and says so.
- The token estimates are guesses.
