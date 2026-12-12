# T301 independent check (Haiku, 2026-12-12)

Scope: re-derive the Part 1 numbers in report.md from the rules in RULE.md, questions.py, select.py, score_e.py and t299 rival.py (FILL variant), without importing or exec-ing those scripts. Then two controls on the same 142 questions with the same answer test.

Script (scratch, not in the project): /tmp/claude-0/s/350354876350/scratchpad/recompute.py
Output: /tmp/claude-0/s/350354876350/scratchpad/recompute-out.json
Run: `cd /tmp && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B recompute.py`
Inputs read only: the window-107 trace files, store-D8.json, store-E.json (read, not rewritten). SEAL files not read. No article text printed.

## Part 1: recompute against report.md

| Item | report.md | recomputed | Equal |
|---|---|---|---|
| Articles | 54 | 54 | yes |
| Articles with questions / no candidates | 32 / 22 | 32 / 22 | yes |
| Body under 2 sentences / 2+ sentences but no candidate | 17 / 5 | 17 / 5 | yes |
| n questions | 142 | 142 | yes |
| Number questions | 103 | 103 | yes |
| Copy k (first sentences at D8 bytes) | 112 | 112 | yes |
| Copy share / SE | 0.7887 / 0.0343 | 0.7887 / 0.034256 | yes |
| Old store k (store-D8) | 53 | 53 | yes |
| Old store SE | 0.0406 | 0.0406 | yes |
| Store-E k | 128 | 128 | yes |
| Store-E share / SE | 0.9014 / 0.025 | 0.9014 / 0.0250 | yes |
| Bar (copy share + 2 SE, count) | 122 | 122 (exact and code-rounded) | yes |
| Hard negatives answered by store-E | 18 | 18 | yes |
| Hard negatives answered by copy | 16 | 16 | yes |
| Hard negatives answered by old store | 12 | 12 | yes |
| Store-E bytes | 54,898 | 54,898 (recomputed = file) | yes |
| Store D8 bytes total / cap | 69,310 | 69,310 | yes |
| Copy bytes | 52,937 | 52,937 | yes |
| Store text bytes (old) | 44,528 | 44,528 | yes |
| Store-E vs copy: both / E only / copy only / neither | 102 / 26 / 10 / 4 | 102 / 26 / 10 / 4 | yes |
| Store-E file content vs recomputed build | n/a | identical per story | yes |

Not checked (outside Part 1): the headline-slot part (b) of report.md (53 questions, store-E 25, copy 29, old 31) and the step-2 prose.

## Rule in code vs RULE.md

- Candidates (numbers = token with a digit; capitalised = [A-Z][a-z]{2,}, not first word of sentence; first 5 distinct case-insensitive, text order, sentences 2+): match.
- Copy: rival.py FILL variant, used as stated. The FILL path can duplicate the first sentence when that sentence alone exceeds the budget. Checked: 0 stories are affected, so no effect on these numbers.
- Sentence split: RULE says "regex split after . ! ? followed by whitespace"; select.py uses an equivalent `\S.*?(?:[.!?](?=\s)|$)` finditer. Same boundaries by reading; not separately tested.
- Budget = store-D8 entry bytes per story: match. Sentence 1 always kept, cut by characters if larger: match (0 cuts needed).
- Score = distinct numbers + distinct capitalised words over bytes of the element `[qs,qe,quote]`: match. Ties by text order, greedy skip-and-continue, kept sentences written in text order: match.
- score_e.py hard-codes the bar as 122 rather than computing it. The computed value is also 122, so the number is right, but the code does not derive it.

## Part 2: controls (same budget, same sentence 1, same 142 questions, same answer test)

Both controls keep sentence 1 (no cut needed) and fill the budget greedily, skipping any sentence that does not fit, and write the kept sentences in text order.

| Store | k of 142 | Bytes | Sentences kept |
|---|---|---|---|
| Store-E (rule E, for reference) | 128 | 54,898 | 332 |
| Control A: plain text order | 105 | 54,640 | 338 |
| Control B: longest sentences first (by characters) | 78 | 54,932 | 223 |
| Copy (first sentences, reference) | 112 | 52,937 | n/a |
| Old store D8 (reference) | 53 | 69,310 | n/a |

Control A reaches 105 of 142 with a rule that counts no numbers or names, so rule E (128) is 23 items above it on the same budget. Control B (78) is below the copy (112), so sentence length alone does not explain the result. Rule E's margin over Control A is the part that depends on its token-counting rule; the report's warning about shared token kinds still applies.

## Verdict

Every Part 1 number recomputes equal to report.md, and the rule in code matches RULE.md, with the small notes above.

VERDICT: PASS
