# Recommendation on the next lever for the CPU reader (2026-12-05, [F2] lead with three [H2] helpers and local MM3)

Every score here is **agreement with Clef** (the GPU model that reads stories today), not accuracy. Nothing here closes a method step. No ledger was written; the main session files what it accepts.

Terms. *Key*: one condition and direction the engine reacts to (for example "prices up"); Clef's 328 yes/no answers per story become keys. *Tolerance*: how far the engine's 180 outputs may move, set in Step 1 (ledger D-0004, F-0020); a ratio of 1 or less is inside. *Catch*: the share of Clef's keys a CPU model also finds. *Replay*: re-running the engine offline on saved Clef answers.

## Result first

**Do not say yes to any of the three options as they were put to you.** Options 1 and 2 re-buy work that was already done and measured in October; option 3 was offered without saying what stopping leaves on the table.

**One recommendation: stop paying for a CPU reader that replaces Clef outright, and decide one question instead: does "Clef reads less" count as a stage toward the goal?** If yes, the next step is one confirmation run (about 1 GPU hour, details below) of a reader that already met its bars once with Clef doing about a third of the work. If no, the evidence says stop the reader line; no option on the table reaches "no Clef" inside tolerance.

Why:
1. **CPU alone is far from the bar, and more of the same does not close it.** Fine-tuned encoders on about 13,000 Clef-labelled stories, seven rounds on Kaggle, catch 39 to 49% of Clef's keys against a bar of 90% (F-0127, F-0129). Doubling the labels adds 3 to 5 points and costs about 30 Kaggle GPU hours (F-0120). Today's small students on full article text sit in the same place (N-0075 to N-0088). Clef asked the same thing in other words misses the per-key target on 7 of 7 keys (N-0075), so a student is being asked to match Clef more closely than Clef matches itself.
2. **What has worked keeps Clef as a checker.** On 300 stories, CPU first with Clef checking met all six bars with Clef at 32% of its question time and 99 of 328 questions per story (F-0112, real Clef on Kaggle, 1.01 GPU hours). It was filed as "fallback, not a pass" under your rule that the CPU reader alone counts. That rule is why it stopped.
3. **New today, CPU only:** 52% of 1,736 and 53% of 752 Clef-read stories give the engine no key at all (`ft0_oracle.json`). A cheap CPU gate that skips stories it predicts empty removed 10 to 19% of story reads with the replay far inside tolerance (worst ratio 0.04 to 0.13). Small, real, unconfirmed on fresh stories.

## Options compared

Rates used: local Clef reads 14.5 stories a minute, about 4.2 s a story (F-0104; CLAUDE.md says about 6 s). Kaggle 2xT4 reads 1.88 a minute (F-0105). One encoder fine-tune on about 13,000 stories took 0.30 to 0.45 Kaggle GPU hours (`data/kaggle/runs.jsonl`, runs mh-r2 to r5, helper count, not re-added by me). The news queue takes in about 2,160 stories a day; reading all of them is about 2.5 GPU hours a day. The live engine has read 2,499 stories in total and none since 11-05, so every saving below is prospective.

| Option | Moves toward the goal by | Evidence for | Evidence against | Not measured | Cost | Your permission | Pass line, and cheapest kill test |
|---|---|---|---|---|---|---|---|
| 1. Fine-tune a small encoder on Clef labels (Kaggle) | Aims at no Clef at all | Fine-tune beat frozen features by small margins (F-0057, F-0058) | Already done: 39 to 49% catch vs 90% bar (F-0106 to F-0129); no student has passed F-0020 | A fine-tune on full article text scored on later days; only 2,486 full-text dated stories exist | 0.3 to 0.45 Kaggle GPU h a run; article text in a private Kaggle dataset | Kaggle upload of article text | Pass: catch 90% at 0.25% false alarms on the 750 later stories. Kill: one run; under 60% ends it |
| 2. Label many more dated stories with Clef (5090) | Feeds option 1 or the small student | +392 recent stories: average precision 0.389 to 0.435 (N-0088) | Same run: replay ratio 2.66 to 2.53, bar 1. +3 to 5 points a doubling (F-0120) | Whether the curve bends on full text beyond 2,500 stories | 2,000 stories = 2.3 GPU h; 10,000 = 11.5 h in under-1-hour pieces | Local GPU | Pass: replay ratio 1 or less on later days. Kill: already failed three forward tests (S05f, S05i, S05j) |
| 3. Stop; open questions and a "matches Clef" track | Nothing toward GPU relief | Honest about CPU-alone | Leaves F-0112 and the skip gate unused | n/a | 0 | none | n/a |
| 4. CPU story skip gate (new) | Removes 10 to 19% of Clef story reads; up to 53% if perfect | FT2 passed its line: 10.2% skipped, ratio 0.04; at a looser cut 19%, ratio 0.07 (`ft2_result.json`) | FT1's pre-named arm failed: 6.5% skipped vs 15% required; my 4 predictions were wrong (`ft1_result.json`). Random skipping of 10% passes 2 of 3 times, so the gate's edge at that size is modest | Fresh stories; the live path (see "case against") | CPU minutes; 0 GPU | Wiring it in is the engine change (yours) | Pass: 15% or more skipped, ratio 1 or less, on stories labelled after today. Kill: under 10% |
| 5. CPU first, Clef checks (F-0112), with 4 in front | Clef at about a third of its time, measured once | All six bars met on 300 stories; conditions 98.3% caught at 0.026% false alarms | Short text only (headline plus description); never run through the tolerance replay; your "CPU alone counts" rule; a two-step variant failed its gate bar on normal Clef (F-0109) | Full article text, later days, engine replay, live wiring | About 1 Kaggle GPU h per 300 stories (F-0112) or minutes on the 5090 | GPU or Kaggle with article text; and that partial relief counts | Pass: 300 or more dated full-text stories, replay ratio 1 or less, Clef at 40% of its time or less. Kill: ratio above 1, or Clef above 60% |

## Strongest case against, and my answer

From the helper assigned to argue against, checked by me in the code and by MM3-0902:
- **The replay does not see everything the live engine does.** On the GPU path the engine also asks Clef for "expected impact" readings, even for stories with no key (MM3-0902 q1 0.84, q3 0.98); the replay has none (q7 0.04) and sends everything to the world level, not to countries (q8 0.05, q9 0.04). Open concerns C-0003 and C-0006 say the same. *Answer: correct, and it limits every replay result of today, not only mine. A skip gate would drop those readings for skipped stories. That is why option 4 is not recommended for wiring, only for a fresh test.*
- **It is not the goal.** The goal says "instead of Clef"; options 4 and 5 keep Clef loaded, so they cut GPU time, not GPU memory. *Answer: true. That is exactly the question I am asking you to decide; I am not deciding it.*
- **Whole-story skips are clustered errors** (C-0002). *Answer: FT1 and FT2 replayed the actual skipped stories, so clustering is in the numbers; headroom was large.*
- **The labelled stories are not the live mix** (full-text stories, round-robin by outlet; empty share 38 to 75% by outlet, helper count). *Answer: not resolved.*

## Who checked what

- Lead [F2], read directly: N-0069 to N-0088, F-0020, D-0004, D-0006, F-0039, F-0047, F-0104 to F-0133, F-0112, F-0134 to F-0139, D-0037; ran FT0, FT1, FT2 (cards written first; scripts and results in this folder).
- MM3 local: one run, MM3-0902, per-question answers above; its scope question came back "partial" (0.43, unsure). One reviewer only, so no split to report. Helpers ran no MM3.
- Helper A (inventory of students and Kaggle): partly superseded by my own ledger read; it missed F-0106 to F-0133.
- Helper B (inventory of router, rates): no earlier whole-story skip test found (greps listed in its report); `s` in the label files is wall time under 6 parallel reads, not a per-story rate.
- Helper C (against): four code objections, three confirmed above.
- **Not done:** a blind re-check of FT1 and FT2 by a second reader; MM3 on the helpers' inventories; the Kaggle hour totals were not re-added by me.

## Still unknown

- Whether any CPU-alone reader can reach the bar: no evidence it can, no proof it cannot.
- What a fine-tuned encoder does on full text on later days (never run).
- The empty-story share on the live feed, and whether options 4 and 5 hold there.
- How much the missing expected-impact and country paths change any replay verdict.
- Whether you need the GPU's memory freed or only its time; options 4 and 5 give only time.

## What you would be saying yes to

1. "A reader where Clef does less counts as a stage; CPU alone stays the end goal." This relaxes your rule that only the CPU reader alone counts.
2. One confirmation run of option 5 with the skip gate in front: 300 or more dated full-text stories, about 1 GPU hour on Kaggle (article text in a private dataset) or under 1 hour on the 5090, pass and kill lines as in the table, written to the ledger before the run.

Not included in that yes: any change to the live engine, more labelling, any fine-tune. If your answer to 1 is no, the recommendation is option 3, with option 1's single kill run (about 0.4 Kaggle GPU hours) as the only test still worth its cost.
