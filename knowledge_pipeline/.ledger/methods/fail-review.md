# Fail review: every failed card gets one

A fail is a result, not an end. Within the same turn the main session writes ONE note on the card that answers five short questions, then files the next card. Keep each answer to one plain sentence.

1. What failed? The acceptance line and the number against its bar.
2. Why? Name the cause class, one of: **design** (the test or the bar was wrong), **method** (the thing under test does not work), **data** (the data cannot answer it), **report** (a slip in a write-up, numbers fine), **claim** (we wrote something the evidence does not show).
3. Was it predictable? Say what check, run before the blind check, would have caught it.
4. Fix: the next card (title, plain), or "none: result stands". A fix never reruns the same test hoping for a different number.
5. Guard: one concrete change so the cause cannot repeat (a line in a skill, a check script, a rule). If none is possible, say why.

Rules
- Never move a bar after results. A changed bar is a new card.
- Before any blind check on a card that covers a set (readers, pages, texts, rows), list every member of the set first and mark each yes or no yourself. The checker should find nothing new.
- Never write a claim of approval, confirmation or measurement that no line in the ledger shows.
- A blind check that fails only on write-up slips: correct the write-up, record the cause class as report, and do not call the result a method fail.
- Fails twice: stop and bring the owner one question and a recommendation.
- Add the lesson to LESSONS_LEARNED.md when the guard is a rule others must follow.
- Before filing a card, test its bar against numbers already on file. If the answer is already certain (T302 needed "0 answers differ" while the best store missed 14 of 142), do not file it: record the result and the next question instead.
- Before a sketch or card promises a page feature, check the data holds the field it needs (T303: the saved trace has no sentence ids, so click-back could not be built). Before a blind check, tick every acceptance line literally against the page, not by intent.
- Live-code fixes (owner's standing yes, L4570): before the first edit, list every script the check needs and where it runs; copy them into the shadow folder (not symlinks to live), run the replay there, record its result in the ledger, and only then apply to live code. An ordering line is scored from two timestamps (the check result and the commit), never from intent. (T312 failed line 3 this way.)
- When a card's bar is the output rate of a NEW check (how often it flags, fails or abstains), run a 100-story pilot first and write that pilot rate in the ledger before setting the bar. A bar set with no pilot measures the check, not the thing. (T314 failed line 2 this way.)
- When a card's wording says 'outside' (outside score, outside truth), print beside every figure shown which kind it is: outside data, our own measurement, the text itself, or never measured. A page that mixes them under one tag lets a reader think our own checks are outside truth. (T321 failed line 2 this way.)
- Label a figure 'outside data' only when the cited ledger line itself names the public data set for THAT figure (and its split, if the label says one). If the line names the set only for training or for another figure, the label is 'our own measurement'. (T322 failed line 2 this way.)

