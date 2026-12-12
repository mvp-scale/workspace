# T301 step 2a: selection rule E (written 2026-12-12 BEFORE store-E.json was built; no scoring run)
Written without opening the question lists or their answers. Text-only rule; no model.

## What is stored
Per article (window 107, 54 articles): `{"id": ..., "sents": [[qs, qe, quote], ...]}`. Whole sentences of the article BODY (text minus the leading headline), each with its start and end offset in the window text (`text[qs:qe] == quote`, same offsets and quote form as the old store's sents table). No claims, no flags. The headline is not stored.

## How bytes are counted (same method as the old store)
Compact JSON (separators `,` and `:`, UTF-8, ensure_ascii off), bytes of the entry as written to store-E.json (per story, then summed). Budget per story = the bytes of that story's entry in store-D8.json (old store, 69,310 B over 54 stories). Total cap = 69,310 B.

## Rule
1. Split the body into sentences (regex split after . ! ? followed by whitespace, as in t299/t301).
2. Always keep sentence 1 of the body. If it alone is bigger than the story budget, cut it at a character boundary so the entry fits the budget (qe moves back; the quote stays an exact slice).
3. Score every other sentence = (distinct numbers + distinct capitalised words in it) / (bytes of its JSON element `[qs,qe,"quote"]`). Numbers = tokens with a digit; capitalised words = [A-Z][a-z]{2,} that are not the first word of the sentence; distinct case-insensitive within the sentence.
4. Take sentences in descending score, ties by text order, adding each one that still fits the story budget (a sentence that does not fit is skipped and the next is tried); stop when none fits.
5. Write the kept sentences in text order.

## What it loses
- Everything outside the kept sentences: stories with a short budget keep sentence 1 plus 0 to a few more.
- All claim structure (s, p, o), negation, modality, attribution, passive flags and the cross-sentence links that the old store keeps for 383 claims.
- Sentences with few names or numbers (explanations, quotes, causes) rank low even when they carry the point.
- The rule counts the same kinds of token (numbers, capitalised words) as the T301 question candidates were built from; it was written without seeing the questions, but the overlap in token kind can favour it on that test. This is a risk for the owner to weigh, not a result.
- The headline text is dropped (the copy rival also drops it).
