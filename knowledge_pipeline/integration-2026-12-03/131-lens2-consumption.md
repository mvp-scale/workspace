# 131 lens 2: human consumption and learning (visual consolidation, briefing, question loop)

Written 2026-12-03 by `[S?]` (Sonnet 5.5; effort digit unknown: no `effortLevel` in ~/.claude/settings.json). Read-only on the workspace; web search only (standard mode, no hosted model call, no GPU, no browser).
Marks: `[URL]` = from a web search result (I read search summaries, not full papers, unless stated; figures are as the snippet gave them and need checking against the original before anyone cites them in the ledger). `[F path:line]` / `[Lnnnn]` = a workspace file or ledger line I opened. `(mine)` = my own reading or proposal.

## 0. The answer in one paragraph (mine)

Build **"Brief + Ask"**: four pictures made only from fields the knowledge layer already stores, each with a fixed one-line question strip under it, and a question loop whose questions are **templates over the typed graph, answered by a verbatim quoted evidence sentence** (no model-written text in the render path, which keeps D1 closed). The pictures are (P1) a Map of where the news is, (P2) a Support picture that shows every repeat as depth (independent publishers as dots, syndicated copies as rings, "also in k Areas" as ticks), (P3) a Change picture (what is new, updated, reversed, disputed since the cut), (P4) an Impact picture (which neighbouring Areas and capabilities share the changed facts, plus what the sources say comes next). A question after each picture picks a neighbouring node (same development, same capability in another Area, the other side of a dispute) so the reader moves sideways along the graph. Reader state (what they answered right) lives per viewer, dims what they know and lifts what is new. "Learns faster" cannot be proven without humans, so I propose five pre-registered proxy tests, each stating what it does not prove (section 8).

## 1. What the record already says (read first, not trusted from summaries)

- Owner goal restated, repeats = depth, consumed is not learned, 3-4 pictures, question loop: [F scratchpad/fable-idea-alignment.md section A].
- The honest limits today: all bars are ours; speed and retention unmeasured; development card is still old prose (389-959 words); compression is about 1.0:1; no stored foundation across windows [F GO.md:24-28].
- The reader measure V2-B (coverage per word) FAILED: first screen 0.0050 vs headline list 0.0066 (window 101), 0.0056 vs 0.0077 (102); bars 1 and 3 failed; "98 percent of anchors are long-tail names that no 170-word screen can name" [L3066]. My reading: this does not say pictures fail; it says **a picture cannot be judged by how many names it prints.** A picture buys structure (breadth, depth, change); facts are reached by asking. Any new measure must score salient, reinforced facts, not all anchors.
- Rules already written and reusable: type-to-encoding table E1-E12 and composition rules C1-C6, S1-S7 synthesis safety [F playbook/design/presentation-process/type-encoding-rules.md]; reader-first method KIT -> GDTA -> ICD 203 -> SAGAT [F playbook/design/reader-first-briefing-method.md]; E12 already specifies a "Recall first" block (last visit's remember-lines as prompts) citing retrieval-practice work; C5 forbids model-written prose in the render path.
- `educate.py` has six sections and an "adjacent" list built from capabilities and Area siblings, all templated, text only in TEMPLATES [F projects/world-state/educate.py:4,16,144,194]. That is the seed of the question loop.
- knowledge.json already stores what depth needs: `edges[].strength`, `independent.sources[{pub, arts, copies, how}]`, `fragments[{art,pub,sent}]`, `contested[]` with earlier/later/reversal, `capabilities[].areas_n` (bridging), `growth[]` [F projects/world-state/KNOWLEDGE_SCHEMA.md:13-30]. Ladder rows and "+N after the cut" exist [F projects/world-state/ladder_v0.py:1-8]; served at `/api/raw/ladder`, `/api/raw/knowledge`, `/api/raw/concepts` [F simulation/server.py:262-291].
- Missing: stored foundation across windows; Subarea; stable development ids across windows; reader state ("cut" is a default of the last 25% of the window) [F GO.md:27; fable-idea-alignment B1 table].
- Reinforcement precision measured 95% / 88%; join F1 0.51 on ECB+ [F fable-idea-alignment B1, citing 00.1:123]. So depth counts are usable but not exact; the picture must print them as counts with the "provisional" word.

## 2. Reconnaissance: how leading systems and research do this

### 2.1 News aggregation and coverage views
| System | What it does | Lesson for us | Source |
|---|---|---|---|
| Google News Full Coverage | Story package with timeline of events, perspectives, same blend for every reader; timelines added because context of "how an article fits a longer timeline" matters; a critic notes timeline entries not always clearly tied to the story | Timeline per development is standard; entries must be tied to the story by a printed reason (we have that rule: no link without a printed reason) | [https://blog.google/products/news/building-google-news-everyone-retrospective] [https://uxdesign.cc/google-news-the-full-coverage-feature-d83a9e92b714] |
| Ground News | Bias Bar: percent of rated sources per side; Blindspot feed from stories one side under- or over-covers, by a mean/standard-deviation rule on the top 100 stories; relies on third-party ratings; critics analysed it | The best-known "who covers it" encoding is one stacked bar per story; coverage asymmetry is a first-class signal. We have no bias ratings (and should not invent them): our analogue is **independence and Area spread**, not left/right | [https://help.ground.news/en/articles/245249] [https://ground.news/rating-system] [https://www.cjr.org/analysis/the-business-of-balance-ground.news.php] |
| Event Registry | Online clustering: each new article joins a cluster or starts one; cluster becomes an event past a size threshold; clusters per language, linked across languages with Wikipedia-based similarity; ~15M articles to ~1M events (2015) | Event = cluster with threshold, which is our development; their clusters are monolingual-first, as ours are single-window | [https://arxiv.org/abs/1512.07046] |
| Particle | Story-based (not article-based) summaries, styles (5Ws, ELI5), "Opposite Sides", political spectrum chart, flags one-sided coverage; summaries by GPT-4o with human oversight | The market direction is story-level, model-written summaries. Our difference is deliberate: **templated text with a quoted source sentence**, no model prose (their route has the faithfulness risk in 2.5) | [https://techcrunch.com/2024/11/12/particle-launches-an-ai-news-app-to-help-publishers-instead-of-just-stealing-their-work] [https://www.techradar.com/computing/artificial-intelligence/a-news-app-is-using-ai-to-curate-clarity-over-clickbait] |

(mine) Gap in all four: none shows **depth as independent support vs copies**, none stores "known to you," and none asks the reader a question. That is where this design can differ, and it is also why there is no industry benchmark to copy for the loop.

### 2.2 Briefing and situation awareness
- ICD 203 analytic standards: sourcing, uncertainty in fixed words, alternatives shown, change indicators; already adopted in our reader-first method and E8, E9, E10 [https://www.dni.gov/files/documents/ICD/ICD-203.pdf] [F reader-first-briefing-method.md].
- SAGAT meta-analysis (243 studies) and the freeze-probe critique: the test must use goal-derived queries scored against data, and the freeze can disturb the task [https://journals.sagepub.com/doi/10.1177/0018720819875376] [https://link.springer.com/article/10.1007/s10111-018-0527-6]. Relevance: SAGAT is a human test; here only its idea (goal-derived queries scored against data) is reused for model readers.
- BLUF/Minto: one remember-line at top of each card (E12). Already in our rules.

### 2.3 Data-visualisation for density
- Alluvial diagrams show how cluster membership flows between states over time, with significance tested by bootstrap [https://arxiv.org/abs/0812.1242]. Use for P3 (state of each assertion before and after the cut), not for the whole graph.
- Obsidian-style graph view: widely reported as a "hairball" after a few hundred notes; users find the local graph useful, the global graph mostly decorative (forum and blog evidence, weak) [https://forum.obsidian.md/t/whats-the-point-of-the-graph-view-how-are-you-using-it/71316]. Consistent with our E7 choice: matrix beats node-link at scale. **Do not ship a node-link graph picture.**
- Uncertainty display: a survey of 86 uncertainty-vis studies finds evaluation mostly measures performance and satisfaction, and interval displays are hard for novices and experts [https://idl.uw.edu/papers/uncertainty-eval-survey] [https://arxiv.org/html/2411.10482]. (mine) So print the certainty word plus lightness (E9), not error bars.
- Small multiples, Tufte; position on a common scale (Cleveland and McGill); preattentive colour: already the basis of E1-E3 [F type-encoding-rules.md]. Treemap/icicle evaluation: my searches returned nothing; I do not cite any. (mine) Choose icicle/stacked rows only because they keep one aligned scale; flag as untested.

### 2.4 Learning science
| Finding | Number as given | Use | Source |
|---|---|---|---|
| Testing effect (practice tests beat restudy) | meta-analysis g = 0.70 (Adesope 2017); earlier g = 0.50 (Rowland 2014); multiple-choice at least as good as free recall; benefit with or without feedback | Question after each picture; multiple choice is fine and checkable | [https://journals.sagepub.com/doi/10.1177/1475725717695149] |
| Prequestions / pretesting | preregistered meta-analysis 2024: g = 0.54 for the specific questioned content (k = 97); generating an answer beats only reading the question (g 0.65 vs 0.22 in an earlier analysis, as reported in a 2026 review); integrative (broad) prequestions helped even unquestioned material (d = 0.60, one study) | Ask **before** revealing a picture's detail; make the reader commit to an answer; prefer integrative questions (about a relation, not a name) | [https://doi.org/10.3758/s13423-023-02353-8] [https://link.springer.com/10.1007/s10648-023-09814-5] |
| Spaced retrieval and schedulers | DSR memory model; FSRS open source, in Anki since 23.10, parameters fitted from review history | Re-ask a concept later, scheduled by estimated retrievability; FSRS is a free, CPU-only reference | [https://docs.ankiweb.net/faqs/what-spaced-repetition-algorithm] [https://github.com/open-spaced-repetition/fsrs4anki] |
| Knowledge tracing and ZPD | BKT (binary mastery) vs deep KT; ZPD-based KT improves over BKT in one adaptive-practice study; items should be neither too hard nor too easy | Pick the next question in a difficulty band; the ZPD evidence is a single study, so treat the band as a parameter, not a fact | [https://arxiv.org/html/2403.13179v1] [https://ar5iv.labs.arxiv.org/html/1904.12268] |
| Multimedia principles | signaling d = 0.38 (29 studies); segmenting small-medium effects (56 investigations); overall g = 0.37 on Mayer's corpus | Fixed block order, words next to marks, chunks of at most 8 cards (already C2, C3) | [https://pmc.ncbi.nlm.nih.gov/articles/7940870] [https://www.doi.org/10.1007/S10648-018-9456-4] |
| Dual coding | no direct result found; only as the base of the multimedia theory | Redundant coding rule (every mark carries a word or number) stays; do not cite dual coding as separate evidence | (search found none) |

Caveat (mine): almost all of this is from classroom or lab text learning with humans. Whether it transfers to a news-state brief is an assumption, which is why the loop ships PROVISIONAL.

### 2.5 Question generation and the faithfulness risk
- LLM-generated questions are judged on answerability, coverage, type; answerability is typically checked by asking an LLM to answer from the context [https://arxiv.org/html/2501.03491v2]. Faithfulness metrics: exact match underestimates, LLM evaluators often overestimate [https://arxiv.org/pdf/2501.00269]. (mine) A model judging its own questions is the weak spot; a template whose answer is a **substring of a stored source sentence** can be checked with a string match, no judge.
- Copies mistaken for confirmations: a preprint (as reported by the search) finds 18.9% of 200,000 CC-News articles have a near-copy at another outlet, that LLM judges and continual learners count copies as separate confirmations, and that a MinHash detector misses LLM-written rewrites [https://www.opentrain.ai/papers/copies-are-not-confirmations-how-news-duplication-fools-llm-judges-and-continual--arxiv-2611.09203/]. IJoC: 30% of items wholly dependent on agency copy in an older study, later work found lower reuse and more attribution [https://ijoc.org/index.php/ijoc/article/download/9904/2777]. Relevance: syndication-vs-independent is a real, measurable distinction, and our `independent.sources[].copies` field is built for it. Our own copy share is not in what I read (unmeasured).

### 2.6 Personal knowledge tools
- NotebookLM: answers carry inline citations that point to a passage in your own uploads (reviews) [https://www.unite.ai/notebooklm-review/]. Lesson: **the citation is the product**; same as our "every line cites assertion ids" (S2). My searches for Perplexity Pages and Readwise returned nothing usable; I make no claim about them.
- Anki/FSRS: scheduling by memory state (above). Obsidian: graph hairball (above).

### 2.7 Five findings that drive the design
1. Practice questions beat re-reading (g about 0.5-0.7); prequestions that make the reader generate an answer help, integrative ones even for unasked material. [Adesope; 2024 prequestion meta-analysis]
2. Copies are not confirmations; the share of near-copies in news is large (about 19% in one corpus). [opentrain/arXiv 2611.09203]
3. Mainstream news tools show timeline and coverage balance, and the newest ones use model summaries; none ask the reader questions or show independence. [Google, Ground News, Particle pages above]
4. Node-link graph views become hairballs; matrices, aligned bars and flows scale. [Obsidian forum; alluvial paper]
5. QA-based and LLM-judged faithfulness are unreliable on their own; verbatim-span answers are checkable by string match. [arXiv 2501.00269, 2501.03491]

## 3. The four pictures (mine, built from existing fields)

Common rules (from E1-E12, C1-C6): one reserved accent hue = new since the cut; one reserved hue = disputed; lightness of one neutral hue = certainty; every mark carries its word or number; one shared day axis; at most 8 full rows above the fold, the rest one-line rows; no model text; gap line (E11) where data is missing; phone width stacks. Every picture has a one-sentence title that is a **template filled from fields** ("N of M developments in <Area> were reported by 2 or more independent outlets"), not prose.

### P1 Map: where is the news (breadth)
- Answers: what is happening, in which Domain (IPTC level 1) and Area, how much of it is new. 
- Encoding: icicle-style rows, two levels (Domain, Area), bar length on one common scale = number of developments (or articles, stated in the label); accent hue segment = share with articles after the cut (the existing "+N"); lightness = share reinforced. Top 10 Domains, rest folded with count.
- Data: `ladder_v0` rows (counts exact per [F ladder_v0.py:1-8]); reinforced share per Area from knowledge.json edges joined by anchor. 
- Known problem to say on the page: placement ties decide 45/96 and 61/147 developments [F consensus-digest V8]; print "placement provisional" and use the plurality tie-break fix (T180/V8 option 2) before the picture is trusted.

### P2 Support: how well supported (repeats = depth)
- Answers: for the developments that matter, how many independent outlets, how many only copies, in how many Areas, over what days.
- Encoding (small multiples, one row per top development, shared day axis): filled dot per independent publisher at its first-report day (E2: dots up to 5, bar above); **hollow ring stacked on the dot for each syndicated copy collapsed into it, labelled "+3 copies"** (so repeats are shown as a count, never as text); a tick-mark with "also in k Areas" for bridging; line from first to last report. Row end: certainty word ("single source / reported / established / disputed", S5) with E9 lightness.
- Data: `edges[].independent.sources[{pub, arts, copies, how}]`, `fragments[].sent` (on expand: publisher list with "story root / near-identical sentence / single fragment"), `capabilities[].areas_n`, `growth[]`.
- Companion strip under the rows: a histogram of all assertions by strength (1, 2, 3+) with the share where `collapsed` > 0. This is the honest "compression" view: it shows the repeat structure instead of hiding it, and will show that the 1.0:1 compression is a property of news, not a failure to hide.
- Across windows (the owner's "same evidence captured in different areas"): needs the stored foundation (missing). Until then the row shows within-window depth plus "first seen in this window" and a gap line "history not stored" (E11). With the store, the dots gain a second colour band per earlier window; no new picture.
- Clutter control: a row never prints repeated sentences; only counts, dots, rings, days. The quoted sentence appears on demand (one best-supported sentence = the remember-line).

### P3 Change: what is new, updated, reversed, disputed
- Answers: since the cut (today a default of the last 25% of the window; later the reader's last look), what changed and what is contested.
- Encoding: one alluvial strip per Area (or a single one with Area as colour-neutral swimlanes): left column = "known before the cut" (ghost, hollow), right column = triage verdicts `known / update / new_link / new_concept / conflict` (accent hue for new, dispute hue for conflict); band width = number of assertions. Under it, for each contested pair: E8 two columns, speaker named, both quotes verbatim, "reversal" tag when the later report reverses the earlier (status dead->alive style) [F KNOWLEDGE_SCHEMA contested[]].
- Data: concept triage (`concepts_v0`), `contested[]`, the cut, `counters.new/reinforced/contested`.
- Limit: within one window the "before" side is the first 75%, which is weak; true "known before" needs the cross-window store. Mark PROVISIONAL.

### P4 Impact: what gets touched, and what comes next
- Answers: which neighbouring Areas and capabilities share the changed facts; what did sources say would happen.
- Encoding: matrix, rows = Areas touched by this cut's changes, columns = bridging capabilities (shared lens), cell = number of changed assertions (dot up to 5 else bar); right-hand "Ahead" column in a dashed box, speaker named first, factuality tag "predicted / planned", and the E10 line "likelihood not assessed" unless a probability basis exists. Causal arrows (E6) only where a connective was read in the source sentence ("because / led to"); otherwise co-occurrence is labelled "shares capability", not "causes".
- Data: `capabilities[].areas`, `bridging`, forward statements (EXPECT) per development, cause edges where present.
- Honest limit: "impacted" = shares evidence or capability, not proven effect. The label must say so. The owner's "distil high-level concepts into concrete areas of exploration" is served by this matrix as an **index of where to look next**, which the question loop then walks.

### Order and fold (mine)
Page lands on P1 (the existing ladder), P2 and P3 below as the next two screens, P4 last; each followed by its Ask strip; stage strip with compaction counts above, as in GO.md Flow points 1-2 [F GO.md:31]. Pictures replace the four tabs (GO.md point 3); the per-article journey stays as drill-through from any evidence row (point 4).

## 4. How "new / changed / disputed / impacted" and "repeat" read together (mine)
| Reader's question | Where | Mark |
|---|---|---|
| Is it new to me? | P1 accent segment; P3 right column | accent hue + "+N new since <cut day>" |
| Did it change? | P3 update / reversal | band + "reversal" tag |
| Is it disputed? | P3 pairs; P2 certainty chip | dispute hue + both quotes |
| How sure? | P2 | dots (independent), rings (copies), certainty word |
| Where else does this matter? | P2 tick + P4 matrix | "also in k Areas"; "shares capability <name>" |
| What next? | P4 Ahead box | speaker + quote, factuality tag |

## 5. The question loop (the learning mechanism)

### 5.1 Who asks
**The page asks, from templates; no model writes the question or the answer** (C5, S1-S3; consistent with D1 not approved). Questions are objects in a new read-only module `ask_v0.py` modelled on `educate.py` (all text in one TEMPLATES table, slots from stored fields, pointers to evidence) [F educate.py:4]. A model-paraphrased wording stays a later option for the owner (D1).

### 5.2 Question types (each answer is a stored value; each shows its quoted sentence)
| Id | Template (slots in angle brackets) | Answer comes from | Distractors from |
|---|---|---|---|
| Q-pre | Before P2: "How many independent outlets reported <development title>? 1 / 2-3 / 4+" (a guess, then reveal) | `independent.n` | fixed bins |
| Q-who | "<speaker> was reported to have <predicate> ... what?" (object masked) | edge `object` | other objects of the same predicate in the same Area |
| Q-rev | "Did the later report on <anchor> agree with the earlier one? agree / reverse / differ in amount" | `contested[].kind`, `reversal` | the three kinds |
| Q-side | "Which other Area also holds evidence about <capability>?" | `capabilities[].areas` | Areas without it |
| Q-next | "What did <speaker> say would happen to <anchor>?" | forward statement span | other forward spans in the Area |
The first, Q-pre, is the **prequestion and metacognition probe** (reader's guess of support vs actual): wrong guesses mark which pictures mislead.

### 5.3 How the next question is chosen (mine)
Candidate set = the 1-hop neighbourhood of the node just answered: same development, same anchor, same capability in another Area, the contradiction counterpart. Score = salience (strength x new x contested, normalised) x (1 - p_known) x ZPD band weight (peak where estimated p_known is 0.4-0.8, band is a parameter) minus a penalty for questions answered correctly within their scheduled interval. p_known per concept uses an FSRS-style (difficulty, stability, retrievability) record per concept id, stored **per viewer in browser storage** (a per-viewer convenience; it does not need server state, and does not touch the knowledge graph) [https://github.com/open-spaced-repetition/fsrs4anki]. A correct answer moves one hop **down** (child development, evidence); a wrong answer shows the quoted sentence, then moves one hop **sideways** to the sibling that explains it (the "neighbouring part"); a repeat later is scheduled by retrievability. Cold start: no history means salience only.

### 5.4 How an answer changes what is shown next
- Correct: that development's P2 row gets a "known to you" hollow badge; in P3 the item moves to the "known before" ghost on the next visit; E12 "Recall first" lists its remember-line as a prompt, not a headline.
- Wrong or "don't know": the row stays full, the accent hue stays, and the neighbour question is queued.
- Because the depth store gains a new independent source or the verdict becomes `update/conflict`, the item re-enters as new regardless of what the reader knew (known state expires on change).
- The brief reorders accordingly (changed and unknown first, known last): the "consumed is not learned" test becomes "did the answers move".

### 5.5 Faithfulness guardrails (all mechanical)
1. Every question stores `cites` (assertion id, article id, source sentence). The reveal shows the quoted sentence and its publisher. No sentence, no question.
2. Answer must be a **verbatim span** of a stored sentence (lexical check, same spirit as S3); fail = question dropped, not repaired.
3. Distractors come from the graph and are checked: not equal to, and not a substring of, any object of any edge on the same anchor or slot (so a "wrong" option is not actually also true).
4. Contested items: both sides are shown; a question is allowed only when both sides have a named speaker (E8 rule).
5. Entailment pre-screen on a sample by local Clef, listed in the build report, never a gate (S4).
6. Provisional and gap words: a question about a single-source or disputed edge is labelled with its certainty word; the page never asks the reader to take it as established.
7. Calibration display: after each answer, "you said N; the data says M" for Q-pre, so mismatches expose mistaken pictures.
Risk the guardrails do not remove: the stored assertion itself may be wrong (reinforcement precision 88-95%, join F1 0.51 on ECB+). The question teaches what the graph says; it can teach a graph error faithfully. Printed on the page: "from the pipeline, provisional".

## 6. Plug-in plan and reuse (mine)
- Reuse as-is: `ladder_v0.py` (P1), `slow_consolidate` knowledge.json (P2, P3, P4), `concepts_v0` triage (P3), `educate.py` TEMPLATES pattern and adjacent list (questions), `/api/raw/*` read-only endpoints, E1-E12 rule JSON, S3 grounding check.
- New, small: `ask_v0.py` (templates, candidate scoring, deterministic, CPU); `GET /api/raw/ask?src=...&node=...` returning question objects with `cites`; one extra endpoint field for P2 rows if `independent.sources` is not yet in the page feed; a page section using `Jev.el` and `textContent` only (CLAUDE.md rule), shared `app.css`/`app.js`; inline SVG for pictures (no chart library needed; static rows and dots).
- Do not recreate: the stage strip, ladder, cut, evidence drill-through, knowledge-feed. Old prose development card (389-959 words) is replaced by the E12 card.
- Reader state: localStorage (per viewer, wrapped in try/catch) so no server writes and no change to the engine; nothing is stored in the knowledge graph.
- Cost (CPU only): pictures are views of already-computed JSON; the ladder takes about 1.5 s per window and nothing is cached today [F GO.md:28]. The per-window cache (GO.md ask 6) is the only perf prerequisite. Question generation: linear in edges, milliseconds; selection: neighbourhood only. No model call in the render path, no GPU, no hosted call.
- Sequencing under the owner's HOLD (GO.md line 1) and rules: nothing starts before the owner answers the asks (flow, layer mapping, sub-concept source, outside-truth option). I propose the order with a ledger prediction first: (1) P2 on the current knowledge.json (needs no new data); (2) Q-pre and Q-who on top of it; (3) tests T1-T4; (4) P3, P4; (5) cross-window store. Announce each page change first and render at 1300 and 390 px before showing (owner rules in memory).

## 7. Risks and what would make me abandon it
| Risk | Why | Abandon or change when |
|---|---|---|
| Pictures do not beat a headline list for a model reader on salient facts | V2-B already failed on coverage of all anchors [L3066] | T1 below fails on two windows after one redesign: drop "pictures carry facts"; keep them as navigation and ship only the ask loop on the existing ladder |
| Independence counts are wrong (syndication detector, join F1 0.51) | Depth is the owner's core idea and it rests on this | T4 shows copy-collapsed counts rank salient facts no better than raw repeat counts: stop printing depth as a headline mark, show it as detail only |
| Template questions feel mechanical, shallow (names and counts, not understanding) | Integrative prequestions help most [2024 meta-analysis]; templates give mostly fact questions | Owner reads 10 questions untimed and says they are trivial (that is the owner as stakeholder, not a rater); then offer D1 paraphrase under the entailment check, not before |
| The loop teaches graph errors | Stored assertions are 88-95% precise at best | T3 faithfulness below the bar, or reinforcement precision drops on a new window |
| Alluvial/matrix too dense on a phone | 390 px rule | Render shows unreadable at 390 px: fall back to a ranked list with the same marks |
| No cross-window store, so P3 "known before" and the across-window depth stay weak | Missing since 10-30 [F fable-what-paused section 1] | If the store is not built, P3 stays in-window and is labelled so; do not fake it |
| The impact matrix reads as causation | co-occurrence only | Label "shares capability"; remove P4 cells that have no printed reason |
| Measurement trap: proxy gets optimised and mistaken for learning | speed and retention are unmeasured and humans are banned | Every report prints "proxy; learning not measured"; never use the word "learns faster" without that line |

## 8. Pre-registered tests for "learns faster" (no human raters)
General rules for all: ledger prediction before any run; data, metric, bar, baseline written below; CPU only; no hosted call; Clef local only after the ledger prediction and per CLAUDE.md (local Clef approved; memory says ask before a local GPU job, so the CPU extractive reader is the default and Clef is the second reader if the owner says yes); no tuning of the bar after seeing a result; ledger score with the run id. P(pass) values are my guesses, not data.

### T1 Screen sufficiency: does the picture text hold more answerable salient facts per word than a headline list?
- Data: Wikipedia Current Events items for the two window days (public; the T174 per-date cache is already approved in L2870 [F consensus-digest V3]); build cloze questions mechanically (mask one entity or number in each entry); keep only items whose answer string occurs in at least one window article (answerability filter; report how many dropped).
- Arms, equal word cap (the cap printed, e.g. 300 words): A = all text nodes of P1-P4 plus remember-lines; B = largest-first development titles; C = A's words ordered by reinforced edges only (ablation); D = closed book (no text); E = oracle (full articles).
- Reader: local extractive QA model on CPU (and Clef as second reader if allowed). Metric: exact-match / token F1; paired bootstrap 95% CI over questions, two windows.
- Bar: A minus B >= +0.10 F1 with CI lower bound > 0, in both windows; closed book D <= 0.40 (else the questions leak and the test is void); A >= 0.5 x E.
- Predicted: P(pass) 0.35 (V2-B history). 
- Proves: the shown text contains more answerable salient facts per word than headlines, for a model reader. Does not prove: that a human reads it faster, remembers it, or understands structure; question source is salient Wikipedia items, so long-tail facts are not tested.

### T2 Depth earns its place: does independence-counted support predict what is notable?
- Data: same Wikipedia current-events day lists as outside truth for "this event/fact was notable enough to be written up"; the window's edges with strength.
- Compare three scores per edge: raw repeat count (copies counted), independent count after syndication collapse (ours), single flag. Metric: AUC (and precision at k) for predicting "the fact appears in a Wikipedia entry for that day" by our matcher (exact string / anchor match; matcher recall reported).
- Bar: independent-count AUC >= raw-count AUC + 0.03 and precision of strength >= 2 at least 2x that of strength 1, both windows.
- Proves: counting independent sources is a better importance signal than counting repeats, which supports showing depth as the ranking key. Does not prove readers use it well; matcher is weak (the same weak point as option C in V2).

### T3 Question faithfulness (guardrail test)
- Data: 200 questions sampled by seed across types and both windows.
- Checks: (1) answer is a verbatim span of the cited sentence: bar 100%; (2) distractor validity (not equal to or contained in any object on the same anchor/slot): bar >= 98%; (3) answerable from the cited sentence alone by the local reader with the options hidden: bar >= 95%; (4) cited sentence actually in the cited article: 100%. Baseline: a random-sentence cloze (bar for (3) must exceed it by construction).
- Proves: questions are answerable from stored evidence and not self-contradicting. Does not prove the evidence is true, nor that the question teaches anything.
- If D1 is ever approved, repeat for model-paraphrased questions with the same bars; any shortfall keeps D1 closed.

### T4 Selector efficiency (simulated learner, stated assumption)
- Data: the knowledge graph of one window; a simulated learner with synthetic guess/slip/learn rates (BKT parameters fixed before the run, three settings), 20 seeds.
- Arms: neighbour-chosen questions (section 5.3); random questions; salience-only fixed order; and neighbour with ZPD band off.
- Metric: questions needed to reach 80% mastery of reinforced edges.
- Bar: neighbour selector <= 0.70 x random and <= 0.85 x salience-only, in all three parameter settings.
- Proves: given the assumed learner, walking the graph is more question-efficient than the alternatives. Does not prove a human learns faster; the learner model is ours, so the result is as good as the assumption. It is a software check on the selector, not evidence on people.

### T5 Warm replay: repeats become depth without being re-shown (needs the cross-window store)
- Data: window 2 replayed against a stored window 1 (round 4 in the 00.1 draft; not yet possible).
- Metric: share of window-2 shown text that restates an assertion already stored; share of repeated assertions whose depth count (independent sources, Areas) increased on the page.
- Bar: redundant shown text <= 0.5 x the no-store baseline and depth increments shown for >= 90% of repeated assertions; known edges never shown as text again.
- Proves: the "store once, add depth" behaviour works as designed. Does not prove usefulness to readers.

What none of T1-T5 proves: that a human learns faster, remembers longer, or makes better decisions. The only test that would is a human study, which D56 bans. If the owner ever wants a human-side signal the closest allowed option is the owner's own untimed look at the PNGs (option 1 of 00.1 section 4), which is a stakeholder check, not a measure. Every report must state this.

## 9. What I did not verify (honest list)
- Web figures come from search-result summaries; I did not open the full papers. Specifically unverified: the 18.9% near-copy share and the paper's id (arXiv 2611.09203 as shown in the URL), prequestion effect sizes, ZPD-KT.
- I found nothing usable on Perplexity Pages, Readwise, treemap/icicle evaluation, or dual coding as a separate result.
- I did not run any code, read the live page, or measure our own copy share (collapsed copies) or how many questions the graph can support; the template yield is unknown until `ask_v0.py` is prototyped (first measurement to take, CPU, minutes).
- I did not read the full expert notes A/B/C or R1-R3 in `_remove/knowledge-viz-plan/` line by line; I relied on the digest, the 00.1 draft section 4/5, the type-encoding rules and the reader-first method. The encodings in section 3 are consistent with E1-E12 but have not been reconciled with expert A's notes (check before building).
