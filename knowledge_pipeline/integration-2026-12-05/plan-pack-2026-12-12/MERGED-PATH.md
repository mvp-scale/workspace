# Merged path (Phase 3), 2026-12-12
Sources: STRATEGY.md (Fable) refined by four blind Sonnet reviews: C = REVIEW-cost.md, M = REVIEW-measure.md, Q = REVIEW-sequence.md, S = REVIEW-simple.md. Rule: keep a change when 3 of 4 reviewers match by action; dissent is listed. Nothing here is run or scored. Facts marked CHECK go to a blind Haiku before any card is filed.

## What the four agree on (4 of 4)
- Register first, not last: spent and sealed data, judge, metric, baseline and bar for every package, as a script or pre-step (Fable's A6, M's M0, C's A0, Q's A6a). A5 (measurement harness on ECB+) and this register can start today with no owner gate.
- A4's bar "store at most 1.0 times raw text" is wrong: it can't fail or it is passed by a near-copy (titles alone are 0.28 of raw, S; quotes alone near the size of the raw, M; about 125 bytes per claim, C). Replace it: store at most 0.50 of raw bytes on window 107 PLUS a retention test and a "what is lost" list; register a failure prediction first. The 43.9 ratio compares working files to text and is not a store baseline.
- A1's "at least 1 multi-publisher story, else record the finding" can't fail (vacuous on windows with 0 multi-publisher stories).
- B1's bar 0.828 is below the 0.8537 that one threshold tuned on ECB+ train already scores on the ECB+ test (L3020, L3043): Fable's "a model is clearly needed" is NOT supported. Score the tuned-threshold rule first with a leave-topic-out dev run and one labelled test run; train the pair-judge model only if that fails. ECB+ test is worn (scored 3 times per S, 5 ways per M: CHECK), so the one test run is labelled as such.

## Kept by 3 of 4
- Fold B3 (what is new per article) into the store writer; drop its claim-status half (no public truth). CUT as a package (C, S, M; Q dissents: keeps it, owner-gated).
- Defer T277, T279, T283 (C, S, M defer; Q splits into B4a and B4b). B4 shrinks to writing the concept-ladder rows.
- Merge A2 (replay pin), A3 (literal evidence spans, T276) and A4 (store writer) into one builder with three outputs and three separate pass lines (C, S; M and Q keep them separate, so the pass lines stay separate). A2's "all 8 hashes equal" cannot pass as written because the output folder path is baked into the files (Q; CHECK): fix the bar before the run.
- A1 becomes a 300-story pilot first, with the story pool and text frozen into git-ignored data/ (text expires after 7 days, so the saga work must not depend on the clock) (Q, C, M); then up to 600 stories only if the pilot is under the one-hour cap by margin (600 stories is about 45 minutes).
- C1 and C2 run together on Wikipedia Current Events cut into day-windows (S, C, M); the C1 bar "90 percent of ids survive" cannot be told from the 5 of 6 baseline (M): fix first. C2 links on the same actor and scores same sub-concept and cross sub-concept links separately, because the owner's NVIDIA example (an expose, then a leadership outbreak) is two different sub-concepts; baseline standard errors first (power check with 39 saga candidates) (M, C, S).
- SEAL-A: held by default; quote the publisher-held-out 0.790 at 0.64 answered (L3675) for live topics; SEAL-B confirmation restored for T277's survivors, DEV ablations capped (M, Q).
- Owner decisions reduced to six (merge, drop or move the rest): (1) run a window of 300 then up to 600 stories and name its run id (merge STRATEGY 5 and 6); (2) one per-source threshold set on public train data (merge 1 and 8); (3) live-code edits for A2 and A3 (never asked in STRATEGY); (4) the one-sentence quote and the point where raw text is dropped; (5) SEAL-A stays held; (6) the topic-promotion rule, moved after C2.

## Dissent and open points
- B2 (independence by publisher owner): C and S cut it; M and Q keep it (M adds a copy-rule truth test). It passes vacuously on live windows. Decision: run only if A1 finds a multi-publisher story; otherwise parked.
- C3 (retention gate): S folds it into the pull-out test; the others keep it last. Keep, last, owner policy.
- C4 (name-masked typing, contradiction score): S cuts it; keep as conditional, parked.
- ECB+ test is the only on-disk event grouping truth, but each "document" is only its mention sentences (median 2 sentences, about 285 bytes; M, CHECK). So ECB+ measures grouping (property 1), NOT the compact size, the pull-out test or retention (properties 3 to 5). S's "prove the target on ECB+" proves grouping only. A full-text event set with a licence check (M's N1) or the real window text is needed for properties 3 to 5: owner decision on licence.
- Fable and S disagree on SQLite versus a plain JSON file for the store: S says JSON; decide in the builder, record why.

## The path (lanes; each package gets a card only after the blind check and MM3)
Lane 0, today, no owner gate, CPU, low: R0 register (script) | A5 ECB+ harness (reproduce 0.6357 at 11 groups and 0.7776 at 27 groups within 0.005, else the harness is wrong) | A7 run Read and Extract tools on the 206 test documents so B5 is not circular | G25 fix the monitor/health stream (console not answering).
Lane 1, behind owner yes on code edits and a window: A1p 300-story pilot (frozen pool) | store builder (A2+A3+A4) with the new size bar.
Lane 2, grouping and compaction: B1 threshold-rule score (leave-topic-out dev, one labelled test), then the model only on failure | B4 ladder rows | B5 pull-out test with hard negatives, unanswerable questions and an equal-byte lead-sentence rival (needs full text).
Lane 3, depth over time: C1 and C2 on Wikipedia Current Events day-windows; C3 retention last; C4 parked; T280 after C2.
Existing cards: T274 done; T275 held; T276 into the store builder (DEV only); T277 and T279 and T283 deferred; T278 splits into the replay pin and the A5 baseline; T280 moves after C2; T281 waits; T282 becomes the register.

## Added after MM3-0942 (split, gate fail: goal 0.76 pass; tests 0.23 for 'every weak pass line replaced', control 0.82 for 'relies on human raters or hosted article text')
Who answers the pull-out questions: code only. The questions are made by rule from the public ECB+ gold mentions (slot questions: who, where, when); the answers are read from the compact store by a fixed extractor and from the raw text by the same extractor; no human rater and no hosted or model answerer. Article text stays on the machine. MM3 sees plan text only.
Pass lines replaced (old line to new line, each can fail and has a baseline to print first):
- A1: 'at least 1 multi-publisher story' to 'a 300-story pilot is complete (slow records equal traced) in under 40 minutes; multi-publisher stories counted and reported; if 0, the saga and independence packages run on public data only'.
- A2: 'all 8 file hashes equal' to 'all hashes equal after the output folder path is masked, twice, and a missing module stops with an error'.
- A4: 'store at most 1.0 times raw' to 'store at most 0.50 of raw bytes on window 107, every claim has a quote that passes the literal check, and a retention test and a what-is-lost list are printed; failure predicted and registered first'.
- B1: '0.828' to 'ECB+ test F1 above the train-tuned threshold rule 0.8537 on a leave-topic-out dev run first, then one labelled test run; the model only if the rule fails the dev run'.
- B2: 'no developments count two feeds of one domain as independent' to 'run only if a multi-publisher story exists; else parked (vacuous)'.
- B5: 'retention at least headline-only plus 2 SE' to 'retention above an equal-byte lead-sentence rival by 2 SE, with hard negatives from sibling events and unanswerable questions, on full text (not ECB+ mentions)'.
- C1: 'at least 90 percent of ids survive' to 'ids survive at a rate above the 5-of-6 baseline by a margin the sample can detect (standard error printed first)'.
- C2: 'baseline plus 2 SE' to 'actor-linked sagas on Wikipedia Current Events day-windows, same and cross sub-concept scored separately, power check first (39 saga candidates)'.

## CORRECTIONS from the blind Haiku check (HAIKU-path-check.md); these override the numbers above and in STRATEGY.md and the reviews
- ECB+ test: 206 documents, 20 sub-topics in 10 topics; median 2 sentences, median 219 bytes and mean 247 per document (not 285). Each document is mention sentences, not an article. SUPPORTED on the structure.
- ECB+ test was scored for developments 4 times (L3020, L3039, L3041, L3043); 5 to 6 counting the fact-join run (L2953, L2956). The tuned threshold 0.16 is the argmax of a train-only sweep, then scored once on test (L3020, L3043); not re-run.
- Window 107: article text is 145,184 bytes (not 159,835); it holds only a trace/ folder of 54 article files; the claims stage ran 0 and deferred 54. THE 1,282 CLAIMS ARE NOT IN WINDOW 107. So Fable's 43.9 ratio, the cost reviewer's 125 bytes per claim and the reviewers' A4 arithmetic are NOT supported. A4's 0.50 bar is therefore provisional: A4 step 1 must pre-count claims and bytes on a window that has claims, and the bar is set from that count before the run.
- The replay path claim is only partly supported: the sealed window 107 files hold the literal placeholder '<out>/ticks.jsonl', not a real path; the "path is baked in" defect is UNSURE (the 908-edge claim concerns window 102 scratch folders). A2's hash bar stays 'equal after masking the output path', checked first on one file.
- Wikipedia Current Events 737 bullets over 23 days: SUPPORTED. '39 stories on 2 or more days': UNSURE (no story id in the files). NR_KEEP_DAYS default 7: SUPPORTED (newsreader/nr/serve.py:14).
