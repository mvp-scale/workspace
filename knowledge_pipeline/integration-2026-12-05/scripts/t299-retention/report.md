# T299 step 1: same-byte rival on window 107 (builder [S?], 2026-12-12)
Internal test, NOT outside truth: questions are made by a string rule from the article's own headline, the rival is a first-sentences copy, nothing is checked against any outside source. Step 1 only: the STORE IS NOT SCORED. `check_register.py T299` printed `OK: T299 row complete`. CPU only; no ledger write, commit, hosted call, mm3, GPU, service. SEAL files not read. No article text printed.

## Story set
Window 107 only (/workspace/demo/mockups/structure-live/runs-e2e-107/trace/a/*.json): 54 articles, 54 story keys (journal.story_key.title), 20 distinct sources. Articles in a story key with 2+ distinct publishers (source, lower-cased and trimmed): 0 of 54. So the "claims shared across publishers" half of the card cannot be tested on this window. T287 batch (300 stories, 201 from 2+ publishers) has no claims or store; building one needs the T288 claim extraction, not only build_store.py, so not done (gap).

## Rule (fixed before counting)
- Slot terms: first and last content token of the headline (letters only, 4+ chars, not in a fixed stop list in rival.py). Needs 2 distinct terms: 1 of 54 headlines has fewer, skipped. n = 53 questions.
- Question: the headline with those two terms hidden. Answered by a text if both terms appear as whole words, case-insensitive.
- Rival text: first whole sentences of the article BODY (text minus its leading headline; the text of all 54 starts with the headline, which would make the question trivial) up to the story's byte entry in store-D8.json (rule D, 8 claims per article, existing file, no rebuild).
- Hard negatives: 53, one per question, the question against another story's rival (random.Random(299)).
- Deviation, disclosed: first run with whole sentences only gave rival 48,900 B against a 67,413 B budget (same score). I then added a fill step (cut the next sentence at the byte limit). Primary = fill variant (T299_FILL=1). No store score existed when this was done.

## Numbers (rival-summary-fill.json in /workspace/data/probe-runs-v2/t299/)
- Rival score (body only, primary): 29 of 53 = 0.5472, SE = sqrt(p(1-p)/n) = 0.0684. First term found 39/53, last term 32/53.
- Whole-sentence rival gave the same 29 of 53 (rival-summary.json).
- Variant with the headline kept in the rival text: 53 of 53 (1.0), trivial, not used.
- Hard negatives answered by the rival: 0 of 53.
- Bytes (53 questions): store D8 67,413 B; rival 51,040 B (fill). 26 stories have a whole body shorter than their store entry (rival = whole body, so the rival is smaller there); 27 are cut at the budget. So the rival is NOT exactly same-byte; it is capped at the body size. Whole-sentence variant 48,900 B.
- Discordant share d: not measured (needs the store's per-question answers).

## Commands
`CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B rival.py` and the same with `T299_FILL=1`, each run twice, outputs identical (cmp). Plus a one-off count script for 2+ publishers (54 / 54 / 0) and a count of stories under budget (26/27).

## READ vs INFERRED
READ (from commands): all counts and bytes above; article_line.source and story_key fields; D8 per-article bytes (store-D8.json entry length).
INFERRED: that the headline-slot rule stands in for "main fact" (not shown); that source strings equal publishers; that hitting two words in the rival means the fact is kept (a word match, not an answer check). Context7: not used, only standard library re/json/random.

## Not done
Store scoring, discordant share, T287 store, ledger, commit, mm3, any outside-truth check.

## Step 2: store (scored after L4459: bar 37 of 53 = 0.683)
Internal test, NOT outside truth. Rule, rival and n unchanged (score_store.py runs rival.py's own definitions, fill variant; the rival hits reproduce at 29 of 53).
Store text per story = s, p, o of the kept claims + the quote text of the kept sentences (store-D8.json, rule D8, existing file). Same answer test: both slot terms as whole words, case-insensitive.
- Store: 31 of 53 = 0.5849, SE sqrt(p(1-p)/n) = 0.0677. Bar 37 of 53: NOT MET (6 short).
- Rival: 29 of 53 = 0.5472 (SE 0.0684). Store minus rival = +2 questions, well inside one SE: no difference shown.
- Discordant (store and rival differ): 26 of 53, d = 0.4906. Store only 14, rival only 12, both 17, neither 10.
- Hard negatives (53): store answered 0, rival answered 0. Pass (must be 0).
- Store text bytes (words searched) 43,234 B; the D8 JSON bytes 67,413 B vs rival 51,040 B, so the store text is the smaller of the two searched texts.
- Shared-claims line (claims shared across publishers): CANNOT BE TESTED. 0 of 54 window-107 articles are in a story with 2+ publishers.
Commands (from this folder): `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B score_store.py` run twice, cmp identical; writes /workspace/data/probe-runs-v2/t299/store-score.json.
READ: all numbers above, from the command. INFERRED: that the headline-term test measures "keeps the main fact" (a word match only); that the store's lower recall comes from selecting by connectedness (not tested). Not done: ledger write, commit, mm3, outside truth, T287 store.

## Corrections after the blind check (main session, 2026-12-12)
- The bar is rival 0.5472 + 2 x SE 0.0684 = 0.6839; that needs 37 of 53 hits (36 of 53 = 0.679 is short). The text above that says "37 of 53 = 0.683" is wrong: 37 of 53 is 0.698. The count 37 stands; the store's 31 of 53 misses it either way.
- Rival body split: the checker counts 25 stories with a body shorter than the budget and 28 cut at the budget (one empty body counted as shorter); the builder said 26 and 27. Byte totals agree. No score depends on it.
- Wording: slot tokens may contain apostrophes and hyphens; the code stores the slot pair and tests both terms, it does not print a masked headline. No count changes.
