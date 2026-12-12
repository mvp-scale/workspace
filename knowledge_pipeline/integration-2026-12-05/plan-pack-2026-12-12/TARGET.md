# The end-to-end target, in the owner's words (2026-12-12) and what it means for the pipeline

Owner: read the news and consolidate it so a person (or an agent) can read many articles better, quicker and faster. Compress what is redundant across many sources, and go deep on one channel, where a channel has capabilities, sub-capabilities and focus areas for how to consolidate. Two examples: (1) World News: with 50 similar articles only so much is new; (2) a particular expose about NVIDIA plus a later outbreak of NVIDIA leadership problems: that is a section of its own, grouped together. We do not need to store the raw paragraphs when we pull out the concept, sub-concept, topics, themes and claims. Do that exceptionally well, in a compact form, so a human or an agent can pull it out quickly.

## What that means, as properties a test could check
1. Redundancy compressed: many articles about one event become one development; copies and syndicated text do not count as independent sources; what is new in each article is kept. Measure: articles in vs developments out, and independent outlets per development.
2. Depth on one channel: a saga (one company, one person, one outbreak) is a grouped section over time, not scattered items. Measure: a story arc rebuilt across windows with stable ids.
3. Compact store: concept, sub-concept, topic, theme and claims with evidence pointers; no raw paragraphs kept. Measure: stored size per article against raw size, and what is lost.
4. Fast pull-out: a human or an agent answers a question from the compact store alone. Measure: questions answered correctly from the store against the same questions answered from the raw articles; time per answer.
5. Evidence stays: every claim points to the words that back it, or is marked provisional or open (the north star promise).

## Where this lands in the seven stages
Read (intake, then the raw text can go), Understand (topic, theme, function), Extract (claims, entities, spans), Connect (same-event join, independent support), Knowledge (developments, concept ladder, sagas across windows), World state (what changes), Decision (the answer and the pull-out view).

## Gaps this exposes that Phase 1 did not list (G28 to G31)
- G28 compaction is never measured: no articles-in to developments-out ratio, no stored-size ratio, no list of what is lost.
- G29 no pull-out test: nothing checks that a question can be answered from the compact store as well as from the raw text.
- G30 sagas across time: no cross-window id store (G16) means the NVIDIA example cannot be grouped past one window.
- G31 raw text retention: the news queue keeps article text 7 days (NR_KEEP_DAYS); the target says the pipeline should not need the raw paragraphs after extraction. Policy and the point at which text is dropped are not defined.
