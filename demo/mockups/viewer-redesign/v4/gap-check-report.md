# Gap check report

TOTAL: 341 old strings; FOUND 110, CLOSE 83, MISSING 148.

Old inventory = user-visible string literals in the OLD viewer.html tab functions (script reads the code). New text = the v4/v3 mock pages. FOUND = the normalised string is on a new page; CLOSE = at least 80 percent of its words are present on a new page; MISSING = neither.

## engine: 129 old strings; FOUND 21, CLOSE 29, MISSING 79
New pages: v4/engine.html, v3/engine-elements.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- Later phase
- Can't tell
- finds   of real
- beats guessing ( )
- aria-label
- agreement across versions
- stroke-dasharray
- stroke-width
- Passes every check: right at least 80% of the time over all items (low end of the range), beats always guessing the common answer, finds at least 80% of rare ca
- Fails at least one Ready check. The reason is in the expanded row.
- The score you get by always giving the most common answer. A field must beat this to count.
- Low end of the 95% range minus the target, in points. Negative means short.
- Where the true score probably sits, given how many items were tested.
- Of the real conditions, the share the engine finds.
- Is the field worth classifying at all? Four tests: not too subjective, enough real cases, a source of truth, evidence in the input. Not the same as Consensus.
- Do independent labellers agree? Decided only by the sourced alpha bands (Krippendorff): 0.80 or more Clear, 0.667 to 0.80 Tentative, under 0.667 Reject. Our own
- Alpha 0.80 or more: labellers agree beyond chance (Krippendorff).
- Alpha 0.667 to 0.80: usable for tentative conclusions only (Krippendorff).
- Alpha under 0.667: labellers do not agree beyond chance. Fix the definition before training.
- Same voter twice
- The same model labelling the same item twice gives the same answer this often.
- Sonnet vs Haiku
- Two different models agree this often. Our ceiling: a student should not be expected to beat how well the teachers agree with each other.
- Share of items with no majority. Industry calls this conflict (Snorkel).
- Partly stated, partly judged. Models agree 75 to 90%.
- Needs judgment or subtext. Models agree under 75%.
- Open-source tool that combines several noisy labelling sources into one label and reports each source's coverage, overlap and conflict. We borrow the idea. Not 
- Cleanlab multi-annotator
- Library that builds one consensus label from several annotators and scores every label and every annotator. We borrow the idea. Not installed.
- Training a small fast model to copy a big slow one.
- Model, Annotate, Model, Annotate: pilot-label a small set, refine the definition, repeat.
- Document classification
- Give a whole text one label from a fixed list. The oldest, best-supported recipe.
- Event detection
- Decide whether a text reports an event of interest. Rare events make this lopsided.
- Event-type classification
- Given an event, say which type (ACE and TAC-KBP are the standard sets).
- Ordinal classification
- Labels with an order (minor to extreme). Neighbouring steps are near-misses.
- Counts a near-miss as right. Guessing the middle already scores about 97%, so it cannot prove skill.
- Items nobody scores or labels until the owner says adopt. Stops us tuning to the test.
- Don't build
- padding-top:4px
- how often labellers agree on each answer
- is the field worth classifying?
- padding:4px 0
- opacity:.7
- on a separate fresh set
- Recipe in industry
- : finds real cases
- finds  , target
- real conditions
- Building now
- card etab
- padding:4px 14px
- erow ehd
- ftab ehd
- grid-template-columns:200px repeat(3,80px) minmax(0,1fr)
- padding:6px 0
- padding:2px 0
- margin-top:18px
- evb t-live
- qtab ehd
- Fit: is the field worth classifying?
- your definition: not too subjective, enough real cases, a source of truth, evidence in the input
- sources, Lean proofs, MM3 reviews and planted-bug tests
- vtab ehd
- MB at peak · files   MB model +   MB encoder
- no GPU, no API · loads in   s
- no GPU, no API
- ready ·   partial ·   not yet ·   later phase or untested
- min-width:150px
- card cta
- padding:10px 14px
- font-weight:600
- padding:2px 14px
- Glossary: hover any dotted term on the page
- padding:3px 0
- margin-top:6px

## live: 29 old strings; FOUND 3, CLOSE 5, MISSING 21
New pages: v3/live.html, v3/live-elements.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- aria-label
- Finished per day: green done, red failed, grey other
- No finished runs match.
- padding-top:6px
- +  more, see All runs
- Do labellers agree, and is the field worth classifying?
- clear ·   tentative ·   reject
- of   Pulse fields, by Krippendorff alpha
- Several systems label each item
- plus rules where they apply
- No single system is the label. Each system's own risk is measured by how often it disagrees with the others and with itself.
- Unanimous, majority or split
- split items are left out, shown as contested
- The consensus label is what most voters give. Items with no majority are reported, not forced.
- A small CPU model learns the consensus
- v6b-student is the challenger
- Distillation: a small fast model trained to copy the voters.
- Beat always-guessing, on every item
- Ready needs all four checks
- low end of the range vs the guess rate
- See the Ready rule on the Engine tab.

## map: 10 old strings; FOUND 5, CLOSE 0, MISSING 5
New pages: v4/map.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- aria-expanded
- width:120px
- rt num mt
- margin-top:8px
- grid-template-columns:1fr 80px 40px

## work: 12 old strings; FOUND 3, CLOSE 5, MISSING 4
New pages: v4/work.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- sec hist
- Show fewer
- margin-top:8px
- Why it matters

## training: 87 old strings; FOUND 56, CLOSE 22, MISSING 9
New pages: v4/training.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- Loading training data.
- card tcurve
- days ago
- LIVE · refreshing
- grid-template-columns:minmax(190px,1.3fr) repeat( ,minmax(84px,1fr)) minmax(190px,1.3fr)
- Click a cell for its evidence and source file.
- training rows (thousands)
- l tgroup
- install error

## quality: 31 old strings; FOUND 0, CLOSE 13, MISSING 18
New pages: v4/quality.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- card kpi
- bars lowered
- Passing, thin margin
- gq t-good prov
- Striped: provisional bar
- gq t-good rx
- Outlined: bar was lowered
- padding:8px 4px
- Going in
- Coming out
- card empty
- card fun
- No counts recorded yet.
- sec grid3
- Yield through the gates
- Not measured yet
- applies to
- unsure (corrected L3629)

## rules: 20 old strings; FOUND 11, CLOSE 3, MISSING 6
New pages: v4/rules.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- card kpi
- card bars
- card chips
- sec grid3
- pill t-good
- North star

## world news: 23 old strings; FOUND 11, CLOSE 6, MISSING 6
New pages: v3/world-news.html, v3/world-news-elements.html

MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):
- no-store
- card empty
- Loading operations data.
- No operations data. The /ops route did not answer.
- overflow-x:auto
- Built  Z from the window records under demo/mockups/structure-live.
