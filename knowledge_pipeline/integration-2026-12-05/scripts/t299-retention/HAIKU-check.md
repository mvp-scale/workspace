# T299 independent check (HAIKU-check)

Method: I read rival.py and score_store.py first, then wrote my own recompute script in the scratch folder (/tmp/claude-0/s/350354876350/scratchpad/t299_recompute.py and t299_extra.py). It reads the same inputs (window 107 trace JSON, store-D8.json) and writes nothing. I did not run rival.py or score_store.py, because both write to /workspace/data/probe-runs-v2/t299 and the brief said to edit nothing else. I read report.md only after the recompute. CPU only, Python -I -B, CUDA_VISIBLE_DEVICES unset to empty. No article text printed.

## Numbers (recomputed vs report.md)

| Item | Recomputed | report.md | Equal |
|---|---|---|---|
| Articles / skipped / n | 54 / 1 / 53 | 54 / 1 / 53 | yes |
| Rival (fill, primary) | 29 of 53 = 0.5472, SE 0.0684 | 29 of 53 = 0.5472, SE 0.0684 | yes |
| Rival (whole sentences) | 29 of 53 | 29 of 53 | yes |
| Store | 31 of 53 = 0.5849, SE 0.0677 | 31 of 53 = 0.5849, SE 0.0677 | yes |
| Bar = rival + 2 x SE | 0.5472 + 0.1367 = 0.6839 (needs 37 of 53, since 36/53 = 0.679) | "Bar 37 of 53 = 0.683" | count yes; decimal wrong (37/53 = 0.698) |
| Store meets bar | No (6 short) | NOT MET (6 short) | yes |
| Hard negatives answered | rival 0 of 53, store 0 of 53 | 0 and 0 | yes |
| Discordant: store only / rival only / both / neither | 14 / 12 / 17 / 10 (26 discordant, d = 0.4906) | 14 / 12 / 17 / 10; d 26 of 53 = 0.4906 | yes |
| First-term / last-term hits | 39 / 32 | 39 / 32 | yes |
| Store text bytes | 43,234 | 43,234 | yes |
| D8 bytes | 67,413 | 67,413 | yes |
| Rival fill bytes / whole bytes | 51,040 / 48,900 | 51,040 / 48,900 | yes |
| Body shorter than budget / cut at budget | 25 / 28 (includes one empty body) | 26 / 27 | NO |
| Rival over budget | 0 | not stated | n/a |
| First sentence alone over budget | 0 | not stated | n/a |
| Story keys / keys with 2+ publishers / distinct sources | 54 / 0 / 20 | 54 / 0 / 20 | yes |

## Rule check (code vs report.md)

- Slot terms: first and last content token, 4+ chars, STOP list, need 2 distinct terms. Matches.
- Answer test: both terms as whole words, case-insensitive. Matches.
- Body rule (headline removed, whole sentences up to the D8 byte budget, fill variant cuts the next sentence): matches.
- Hard-negative draw with random.Random(299), one draw per question in sorted id order: matches.
- Wording differences, no effect on counts:
  - report.md says "letters only"; the code's token regex also allows apostrophes and hyphens inside a token.
  - report.md says the question is "the headline with those two terms hidden"; the code never builds a masked headline. It stores the slot pair and tests the rival and store text for both terms.

## Mismatches

1. The bar decimal is wrong: report.md gives "37 of 53 = 0.683", but 37/53 = 0.698. The count 37 is correct (rival + 2 SE = 0.6839 needs 37 hits).
2. The body-length split differs: I get 25 shorter / 28 cut at budget (with one empty body counted as shorter), report.md says 26 / 27. The byte totals beside it match, so the split is the only numeric difference.
3. The slot-term and question wording differences above (no count changes).

Conclusion on the substance: the store's 31 of 53 vs the rival's 29 of 53, the discordant counts, the hard-negative zeros and the bar outcome (not met) all recompute equal. The bar decimal and the 26/27 split do not match, so this check does not pass.

VERDICT: FAIL
