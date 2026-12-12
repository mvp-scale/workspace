# T301 step 1: body-fact questions and the baselines (builder [S?], 2026-12-12)
Internal test, NOT outside truth: questions come from a string rule on the article's own body; nothing is checked against an outside source. Window 107 only. `check_register.py T301` printed `OK: T301 row complete`. CPU only; no ledger write, commit, hosted call, mm3, GPU, download, service; SEAL files not read; no article text printed. No new selection rule written or scored.

## Rule (fixed before counting; full text in questions.py docstring)
Body = text minus the leading headline; sentences split after . ! ? ; candidates only from sentence 2 onward: numbers (tokens with a digit) and capitalised words ([A-Z][a-z]{2,}, not the first word of a sentence); first 5 distinct (case-insensitive) per article in text order. Question = the sentence with the candidate hidden. Answered by a text if the candidate is a whole word in it. Hard negative = each question's candidate checked against one other article's text (random.Random(301)); a hit can be a real repeat of the word. Copy = t299 rival.py fill variant (reused by exec): first sentences of the body up to the story's store-D8 bytes. Old store = store-D8.json (s, p, o + kept quote text). Bar for a new store = ceil(n x (copy share + 2 SE)).
Disclosed fix: my first run matched capitalised words only without a leading quote or bracket; I fixed that (strip leading quote/bracket) after seeing 105 of 141 candidates were numbers. n moved 141 to 142 and the copy 111 to 112 of n; the final numbers below are from the fixed script. The store was not tuned.

## Numbers (command output, step1-summary.json in /workspace/data/probe-runs-v2/t301/)
- Articles 54; 32 have questions; 22 have none (17 have fewer than 2 body sentences, 5 have 2+ sentences but no candidate). n = 142 questions (103 are numbers, 39 capitalised words).
- Same-byte copy: k = 112 of 142 = 0.7887, SE sqrt(p(1-p)/n) = 0.0343.
- Old store (store-D8.json): k = 53 of 142 = 0.3732, SE 0.0406.
- Bar for the new store: 0.7887 + 2 x 0.0343 = 0.8573, count ceil = 122 of 142 (0.8592).
- Hard negatives (142): copy text answered 16, store text answered 12.
- Bytes (54 stories): store D8 JSON 69,310; copy 52,937; store text searched 44,528. The copy is below budget where the body is shorter than the store entry (whole body kept).

## Commands (from this folder)
`CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B questions.py`, run twice per version, `cmp` identical. A one-off count of body sentences per article (17 under 2, 37 with 2+).

## READ vs INFERRED
READ: all counts and bytes above (commands). INFERRED: that hiding a number or name measures "keeps a body fact" (word match only); that the 16 / 12 negative hits are real repeats of common words (not inspected); that the 22 article gap reflects short feed bodies. Context7: not used (standard library re/json/random only).
Not done: any new selection rule, ledger, commit, mm3, outside truth.

## Step 2: store-E (scored once, after L4477)
Internal test, NOT outside truth. Rule E (RULE.md), the 142 questions and the copy are unchanged (score_e.py reuses questions.py and t299 rival.py by exec). Store-E text = the kept sentences (quotes) of store-E.json.
PLAIN WARNING: rule E's ranking counts the same token kinds (numbers, capitalised words) that the body-fact questions are made of. It was written without opening the questions, but the overlap can favour it on (a). Result (a) is therefore not clean evidence that E keeps facts in general.
(a) 142 body-fact questions: store-E 128 = 0.9014, SE 0.025. Bar 122: MET (6 above). Copy 112 (0.789), old store 53 (0.373). Hard negatives answered by store-E: 18 of 142 (copy 16, old store 12 earlier; likely real repeats of common words, not inspected). Discordant store-E vs copy: 36 (E only 26, copy only 10; both 102, neither 4).
(b) 53 headline-slot questions (T299): store-E 25 = 0.4717, SE 0.0686; copy 29; old store 31. Store-E is below both there (headline terms sit in the dropped headline and in sentence 1 of the body only sometimes).
(c) Bytes: store-E 54,898 B against the 69,310 B cap (the copy, 52,937 B, and the old store, 69,310 B).
Commands (this folder): `CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B score_e.py`, run twice, cmp identical; writes /workspace/data/probe-runs-v2/t301/store-E-score.json. Earlier: select.py (built store-E), questions.py.
READ: all numbers above. INFERRED: that the (a) gain comes from the shared token kinds (not tested, no control rule run); that the 18 negative hits are repeats. Not done: any rule change, ledger, commit, mm3, outside truth, 2+ publisher test (0 of 54).
