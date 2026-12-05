# Voter B [S2], lens: measurement validity. Step 3 without human raters.
Terms: TPR = share of real positives caught. FPR = share of negatives wrongly flagged. Fidelity = match to Clef, not accuracy.

## BLOCKER
S-0003 asks for alpha >= 0.667 between 2 humans (+ adjudicator) on our keys; humans are ruled out and 0 of 16 keys has exact public truth.
So the bar cannot be met by any option below. It stays quoted, unlowered, and S-0003 stays open and unmet.

## What can count as a reference
- Human-labelled public data counts only for its own construct and text. TPR/FPR measured there do not transfer to our keys (row 5 and pitfall 10 need transfer).
- Several LLMs agreeing is reliability among correlated labellers, not validity. Method 2.2 and pitfalls 1, 3: shared errors count as extra confirmations. Our voters and juries have the same weakness.
- Latent-class (Dawid-Skene, or two-test/two-population Hui-Walter; the latter is my own knowledge, not in the method) needs conditionally independent sources. Two Clef wordings are about one rater; a student trained on Clef is derived from it. At 2-5% base rates DS can collapse (pitfall 2). It cannot certify TPR/FPR here.
- PPI / DSL (rows 12, 3.2) need gold labels on a sample with known inclusion probability. They save gold; they do not create it. With Clef in the gold slot they estimate the Clef rate, validly, and nothing more.

## OPTION a: public-label stand-ins, narrowed keys
- Measured: average precision, TPR, FPR of the student (and Clef, needs a GPU yes) against dataset labels (MN-DS topics, SENTiVENT events).
- Truth: human labels for a related topic or company-finance event, no direction.
- Keys: at most 6 proxy; accepted by both readers: health_risk up and down, job_security up. Scored so far: 4, and only health_risk up of the accepted three (AP .486, base .0092). The other two have no head.
- S-0003 bar: NO (no alpha on our keys). Closable: none of 4, 5, 9, 10, 11. Step 4 stays "proxy".
- Cost: CPU only for the student. Licence gaps: no MN-DS licence file on disk, article-text terms unconfirmed. Blast radius: small; risk is a proxy being read as truth.

## OPTION b: machine-rater panel plus latent-class model
- Measured: alpha among Clef, other model families and rule readers; DS posteriors per key.
- Truth: none. A model-inferred latent class under an independence assumption that is not shown.
- Keys: 16 nominally; thin keys (inequality down 4, health_risk down 4, job_security up 2 positives) give no usable estimate (Wilson 95% for 2 of 4 is about .15-.85).
- S-0003 bar: NO. A machine alpha >= .667 would look like a pass and would be the bar swapped, not met. Closable: none.
- Cost: new model labelling (GPU, Kaggle or hosted, each needs the owner; hosted Jev with article text is a hard gate). Blast radius: large; the number would flow into step 5 corrections as if it were truth.

## OPTION c: step 3 stays unmet; separate, named fidelity track under a written exception
- Measured: per key TPR/FPR of the student against Clef with Wilson intervals, design-weighted by S3M inclusion weights; PPI/DSL-style daily Clef rates; engine outputs against tolerance (d).
- Truth: NONE. Reference = Clef, the thing being replaced. Claim allowed: "CPU reader reproduces the Clef-driven engine within tolerance". Not allowed: "reader or Clef is correct".
- Reference rule must be fixed first: engine rule (the replaced contract) is primary, majority vote printed beside it. They differ by 3.7x tolerance (S-0002, C-0009/10), so that gap is stated on every result.
- Pass bar already on record (alignment action 4, S05off): worst of 180 outputs / tolerance (d) <= 1. Today it FAILS: 8.36 daily, 2.07 pooled; Clef counts placed by student ranking 0.47 (R-0242), so counting is a main gap.
- Test set: frozen before the next arm, title-deduplicated against training (N-0063: 119 overlaps), input scope stated (full text here; D-0009/D-0017 say headline + ~250 characters).
- Keys: 16 listed; student covers 8; 1 of 16 reaches 100 student-or-Clef positives (R-0237). Redraw cut fixed before looking. Uncovered keys stay on Clef and are shown so.
- S-0003 bar: NO. Closable AS METHOD STEPS: none of 4, 5, 9, 10, 11.
  Closable as fidelity items only (new ids, own bars written first): 5 (corrected or estimated counts), 9 (shared or smoothed-F threshold, as row 9 says), 10 (curve inverted to the step-1 target), 11 (paired bootstrap + Holm, real seeds).
  Step 4 cannot close in any form: "is the student wrong or are Clef's positives wrong" is unanswerable with Clef as reference.
- Option a runs beside it as one extra column "public proxy" that can raise a concern but never passes anything.
- Cost: none now (labels on disk, CPU). More positives or 16-key students need a separate GPU or Kaggle yes. Blast radius: ledger wording and new items; no engine change, no data overwritten; undo = close the new items.

## PICK: c (with a as a side column)
It is the only option whose claim matches its reference. It gains no accuracy knowledge and says so.
Owner would have to allow, in their own words (a D-line; the team cannot decide this, since it concerns the rater gate and method order):
1. S-0003 recorded as unmet without human raters, bar unchanged, not closed and not replaced.
2. Fidelity items for steps 5, 9, 10, 11 may run out of order, each labelled "fidelity to Clef, not accuracy".
3. Any later switch of readers (step 5 engine change) is asked separately, told that correctness against truth was never measured.
Without that D-line: step 3 is parked, and 4-12 numbers remain unclosable agreement notes.
A free search for an exact open-licence truth may continue (B3 sampled files on disk; it was not exhaustive). If one is found for a key, that key returns to the method path, though the alpha clause still needs that dataset's own published rater agreement and an owner ruling that it counts.

## DATA (opened; commands)
- `cat` consensus3/brief.md; "docs/research/2026-10-18 Fable method.md" via `sed -n 1,150p`, `152,236p`, `419,430p`, `grep -n` for PPI/human.
- `node tools/ledger.mjs show S-0003` / `C-0011` / `N-0056` (R-0237, R-0242, R-0243 read there).
- fable-alignment.md, s3-manifest/notes.md and counts.json, b3-truthmap/notes.md and truth_map_v2.tsv, s04-proxy/proxy_scores.json, .claude/skills/decide/SKILL.md, research ledger lines D60, D61, D66 (grep on knowledge_pipeline/.ledger/ledger.jsonl; D60/D61 read truncated).
- Not run: no model, no MM3, no recount. S-0002/N-0063/D-0009 figures are quoted from fable-alignment.md and C-0011, not re-opened. Wilson 2-of-4 figure is my arithmetic.

## WRONG IF
- A file shows a free, openly licensed, human-labelled set matching any of the 16 keys (event, direction, general news) with rater alpha >= .667: then c is premature for that key.
- Or a labeller pair with demonstrated conditional independence of errors exists on trusted data for these keys: then b can bound error rates.
- Check: rerun truth_counts.py and the B3 grep over any new source; count rows with fit = exact (today 0).
- Or any fidelity result gets written as accuracy, or S-0003 gets marked closed: the option has then failed its own purpose.
