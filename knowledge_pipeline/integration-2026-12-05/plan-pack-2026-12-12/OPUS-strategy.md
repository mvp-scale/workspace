# Opus strategy: how to deliver the six remaining elements (2026-12-12, [O3], read-only)
Sources: plan pack (PACK = this folder), ledger lines opened by id, `foundation/foundation-map.md` (FM:line), `scripts/t152-clean-slice/report.md` (CS:line), `t181-judges/judges.tsv` (JT:line), `playbook/00` section 9 (00:279-325), `simulation/index.html:325-328`, `projects/world-state/ledger_split.py:9,19`. INFERRED = my reading, not from a file or line. Nothing here was run or scored.

## 0. Two facts that shape everything
- Two of the six tests share data. T152, T153 and T181's topic row all score on MN-DS (Multi-News Dataset, public labelled news). T154, T155 and T176 all need a current window that is complete and replays to the same files, and none exists yet: w102 is `complete:false`, and its replay was not equal to the seal (FM:6-7, FM:116-117; w106-108 have no window.json, w108 has a trace only, INFERRED from `ls`). So run **two shared passes**, not six separate jobs (section 2).
- **"Run once" is scarce.** The 3,741 never-used MN-DS stories (CS:9,34) can be used for a one-shot test only once. Any tuning or comparison of inputs (T153) on that slice spends it. Split it into SELECT and CONFIRM before anything is scored, and keep CONFIRM sealed.

## 1. The six elements
### T152: topic answers cite their evidence (Understand, feeds Decision)
(a) What we already have
- Landing at setting 700: 0.822 right at 0.695 answered, two guesses, on fresh2 (L1209). That slice has been used, so this is a baseline, not a pass.
- The registered reader (re-ranker plus calibrated line 633): 0.790 at 64% answered, top-1; the confirm half alone gives 0.750 (L3675). Clean slice: 3,741 stories, about 1,200 answered per half at a 0.64 answered rate. 11 of 17 topics reach 30 answered per half (CS:57-66).
- The slice is clean by item only, not by publisher (CS:65). The licence for the story text is unconfirmed (CS:68-70, L2753).
- Citation: 0 of 98 answers trace back to their text (L3725). This is the original card's other half, "every answer cites at least one bundle" (PACK/T152.md:3).

(b) Goal: every topic on a story is right at the D74 rate and points to the words that back it, or the pipeline says "don't know". Stages: Understand, then Decision.

(c) Work packages
- WP1 Write the scoring rule (main session, no CPU, low cost). Input: L1209, L3675, D74. Output: a prereg file that fixes six things: which reader is scored; what "either of two guesses" means; the answered share as a number (my suggestion is at least 0.68 for "about 0.70", recorded as a reading); the SELECT/CONFIRM split by seed; the input text (headline plus teaser, about 64 word pieces, or the full text); the guess baseline (the two most common topics). Pass: the file exists before any run, and a Haiku re-derives the same split ids from the seed.
- WP2 One cached feature pass over the clean slice with every input ON, saving features for each input (Sonnet builder, CPU, medium cost). Pass: rows equal 3,741, and no CONFIRM label is read (checked by an audit-log grep).
- WP3 Choose the cut-off on SELECT only (Sonnet, CPU, low cost). Pass: SELECT reaches at least 0.80 right at at least the WP1 share; if it does not, record a training event and stop before CONFIRM.
- WP4 Citation check (Sonnet, CPU, medium cost). Every answered story stores at least one evidence span whose text contains the words quoted. Pass: 100% of answered stories on SELECT resolve. Any miss fails (same rule as FM:118).
- WP5 One-shot CONFIRM (main session, CPU, low cost). Pass: D74 numbers met, citation 100%, and the topic counts under 30 printed as "too few", not dropped. A blind Haiku reproduces the result.

(d) Blocked on the owner: possibly only "does D74 keep the citation half?" (MM3 Q1 first). Not blocked: everything else. D74 is already given (L4246).

### T153: inputs must earn their place (Understand, Extract)
(a) What we already have
- t233 kNN: 0.695 top-1 agreement with Sonnet (L2518). That is agreement with another model, not truth.
- t233 raw share AUROC 0.808; normalising does not help (L2518). The registry of inputs is in analyze2.py; extend it, do not recreate it (memory "pipeline already defined").
- Alias audit and Wikidata download: still unauthorised (L2549, L2597 Q3).
- The 0.03 has no measured basis (MM3-0932, L4250).

(b) Goal: every input in the reader raises right-at-equal-answered on human labels by a measured margin, or is cut. The result is a smaller CPU chain. Stages: Understand, Extract.

(c) Work packages
- WP1 Derive the bar from WP2 of T152 (main session, low cost). The bar is max(0.03, 2 x the paired bootstrap SE on SELECT), written before any comparison. Pass: written before any ablation.
- WP2 Drop each input in turn using the cached features (no new read) on SELECT (Sonnet, CPU, low cost). Pass: each input gets a gain with its 95% CI at equal answered share. An input is KEEP only if the CI lower bound is above 0 and the gain is at least the bar.
- WP3 Confirm only the KEEP set on CONFIRM, in the same one-shot as T152 WP5 (main session, low cost). Pass: the gain keeps its sign.
- WP4 List the cuts, with ms saved per story (Haiku, CPU, low cost). Pass: every cut input has a removal line in analyze2.py ready, not applied. Applying it is a live-code change and needs the owner.
- WP5 The alias audit stays parked until the download yes. Do not plan around it.

(d) Blocked on the owner: the Wikidata subset download (L2597 Q3); applying cuts to live code (CLAUDE.md owner-only). Not blocked: WP1 to WP4.

### T154: across articles (Connect, then Knowledge)
(a) What we already have
- t226 exact-key joins inside an event: 1,739 groups with 2 or more independent sources, 209 with 3 or more (L2492, `runs/pulse/t226/`).
- The matcher was not kept, at x1.066 (L2492). t221 split-half: Jaccard 0.439 against a shuffled control at 0.0018, already PASSED (L2475). So the card's second pass line cannot fail as written.
- ECB+ (a public event-linking dataset): fact join F1 0.513 against a bar of 0.49. Developments FAILED three times against headline-only 0.778 (FM:53,58).
- Replay does not reproduce the seal: silent fallback, and folder paths written inside files (FM:133-151).

(b) Goal: stories about one event are joined from the stored record, and each claim shows a correct count of independent outlets, checked against ECB+. Stages: Connect, then Knowledge.

(c) Work packages
- WP1 Fix the replay (Sonnet, CPU, medium cost). A missing model now raises an error instead of falling back; relative paths in the outputs. Pass: two replays and the seal hash equal on 8 of 8 files (FM:117).
- WP2 Rebuild the t226 joins from the stored record, with no re-parse (Sonnet, CPU, low cost). Pass: an equal edge set (`g4_edges_exact.jsonl`), and the parse step is never called (counted).
- WP3 Count independent outlets on ECB+ (Sonnet, CPU, medium cost). Pass: written before the run, F1 above headline-only 0.778, or a training event. This replaces the t221 control, which cannot fail.
- WP4 Duplicate detection scored on truth (Haiku scout first: is there a public set on disk? low cost). Pass: a named set with a licence, or "no public truth on disk".

(d) Blocked on the owner: nothing (offline scripts, L2550). It depends on foundation steps 1 and 2, not on T153 in fact. The chain T152 to T155 is a card rule, and MM3-0932 checked the order, not the data need (INFERRED).

### T155: grow the ontology (Knowledge)
(a) What we already have
- 00 section 9 gates (00:279-325). One line in it says "automated promotion requires a human-reviewed evaluation regime; otherwise keep the node provisional", and human raters are ruled out.
- 0 promotions ever; 2,531 clusters fail "seen in several windows" (FM:55,88). t217: 1,881 key-phrase clusters are reusable (L2466).
- Slow clock: 3.1 s a story, so 10,000 stories is about 8.7 hours, against the one-hour job cap (FM:92).

(b) Goal: candidates that recur across windows and pass the section 9 checks become versioned PROVISIONAL entries. "Promoted" needs an outside test that replaces human review. Stage: Knowledge.

(c) Work packages
- WP1 Write the section 9 gates as numbers, each from a baseline (Sonnet, no CPU, low cost; the acceptance-criteria skill). Pass: each of the 6 checks has a number and a source.
- WP2 Replace human review with a forward test: a candidate made at window N must recur in N+1 to N+3 from at least 3 independent outlets (Sonnet, CPU, low cost). Pass: written before the run, and it beats shuffled windows.
- WP3 Distinctiveness against outside lists (IPTC Media Topics, WordNet; already in `structure_pack.py`; Haiku, CPU, low cost). Pass: a candidate is not the same as an existing node by name or alias.
- WP4 Replace the 10,000 figure with "after K complete windows" (K from the foundation step 7 bar, FM:122), run in chunks of under an hour (main session, low cost). Pass: K is set before the windows run.

(d) Blocked on the owner: what stands in for human review (L2597 Q4; "provisional" is the default until he answers). Not blocked: WP1 to WP4 under the label provisional.

### T176: resource tally rules (World state)
(a) What we already have
- Readings approved as provisional (D75, L4246). Open: the line "Draft wording, owner to confirm (R7)" (`index.html:325`).
- The page text quotes "right about 56 times in 100 (step 1 check)". The registered reader now has 0.79 at 64% (L3675), so that number is out of date (INFERRED).
- World state sits at chance: 20.5% against 20.6% (FM:61, L2885). The rules are tested only by `--selftest` on a made-up stream (`ledger_split.py:19`).

(b) Goal: the tally the page shows uses only owner-approved rules, each labelled guess or provisional, with current measured numbers. Stage: World state.

(c) Work packages
- WP1 Text diff (Haiku, low cost). Check that the page text and the ledger_split strings match D75 word for word, and that every number cites a line. Pass: 0 mismatches.
- WP2 Run the state rules on a real complete window (shared pass B) (Sonnet, CPU, low cost). Pass: every state named in spec 2.4 is reached, or listed as "not reached on real data".
- WP3 Owner reads one prepared line with the new number. Pass: his yes, recorded word for word.

(d) Blocked on the owner: WP3 only.

### T181: outside judges (Prove, every trained part)
(a) What we already have
- 7 trained heads. 4 have a partial judge on disk. 5 rows have an unknown licence, and 3 have no outside set (JT:2-14, L3205).
- Proxy scores are labelled proxy and never count as a pass bar (L3227).

(b) Goal: each trained head has a pre-registered score on a public, licensed set, judged against a guess baseline. Where there is none, it says "no public truth" and stays provisional. Stage: Prove.

(c) Work packages
- WP1 Haiku licence check, one Haiku per unknown row, primary sources only. Pass: licence text quoted with its URL, or "not found".
- WP2 Search for candidate sets for the 3 rows with none (Haiku scouts, open licence only, low cost). Pass: at most 2 candidates per head, each with a licence.
- WP3 A numeric bar per head (Sonnet with the acceptance-criteria skill, low cost). Pass: the bar is at least the guess baseline plus a CI lower bound, written before the score.
- WP4 Proxy scores on the four heads that have judges. The topic row reuses shared pass A (Sonnet, CPU, medium cost). Pass: each one is printed with "proxy" and its licence.

(d) Blocked on the owner: downloading any new set. Not blocked: WP1 to WP4.

## 2. The funnel
**Order:** (1) T152 WP1 and T181 WP1+WP2 first, in parallel; cheap, they unlock the rest. (2) Shared pass A (MN-DS, CPU, 1 builder): T152 WP2-3, T153 WP2, T181 WP4 topic row. (3) Shared pass B, in parallel = foundation steps 1-2 (fresh complete window plus replay fix): T154 WP1-2, T176 WP2, T155 WP2 start. (4) One-shot CONFIRM for T152 and T153 together. (5) T154 WP3, then T155 WP2-4 across K windows.

**Parallel:** pass A and pass B (different data); Haiku licence and set scouts throughout.
**Shared reads:** one cached MN-DS feature pass serves three elements; one complete window serves three; one prereg file holds the bars for T152, T153 and T181.
**Haiku replaces Sonnet for:** licences, text diffs, line-id facts, reproducing counts, re-deriving the split ids.
**MM3 instead of an agent for:** yes/no checks on prereg wording, bar derivation and the order of work (section 4). One call costs a fraction of a cent, against about 30k tokens for an agent read (INFERRED).

**Stop (waste):** re-reading the raw ledger (use the pack plus lines opened by id); new consensus votes on decided questions (D74, D75); re-running MM3 on the same split question; new pages (results go to the existing Engine and Reading-gates views); scoring on fresh2 or T28 again; the t221 split-half bar; planning T155's 10,000 as one job; T179.

## 3. Brief for the Sonnet consensus team (three independent breakdowners [S3]: goal, measurement, risk)
Give each one: PACK (INDEX, NORTHSTAR, GOALS-draft, T152-T181.md), FM sections 2, 3 and 5, CS, JT, 00:279-325. Do not give them this file.

Questions for each element: (1) What do we already have on disk that applies? Line ids or file:line for each item. (2) The goal in one plain sentence, and which stage it moves. (3) The smallest set of work packages, with input, output and who (Haiku, Sonnet, main session, owner). (4) A pass line that could fail, written before any run and derived from a measured baseline. (5) Which data or runs can be shared with the other five elements? (6) What one-shot test data does it spend, and how is that kept sealed? (7) What is truly owner-only under CLAUDE.md? (8) Which existing pass line cannot fail, or has no measured basis? (9) What would you stop doing?

Output (YAML, one row per task):
`{element, title<=60, stage, goal<=120, acceptance<=200 (one failing condition, numbers + source line), steps:[<=60 each, 2-4], who, cpu:yes/no, cost:low|med|high, depends_on, owner_only:yes/no, evidence:[line ids]}`.
Merge rule (main session): keep a task when 2 of 3 matched it by action. Dissent is recorded. A blind Haiku checks every cited line id before the tasks go to the ledger.

## 4. MM3 questions (main session; record hosted or local; excerpts only, no article text)
- Q1 Did D74 replace only T152's number, so the 'cites at least one bundle' half stays in force? Files: PACK/T152.md, GOALS-draft.md.
- Q2 Is 'answered share at least 0.68' a fair reading of the owner's 'about 0.70', given L1209 and L3675? Files: PACK/T152.md, CS.
- Q3 Does tuning T153 on SELECT and confirming once on CONFIRM keep the T152 one-shot rule intact? Files: this file sections 0-1, CS.
- Q4 Can T154 start once foundation steps 1-2 pass, without T153 finished, under L2550? Files: PACK/T154.md, FM.
- Q5 Can t221 split-half against shuffled still fail, given L2475 already passed it? Files: PACK/T154.md, t221_splithalf.json.
- Q6 Is a 3-outlet forward test a sound replacement for human review under 00 section 9 for provisional entries? Files: 00 section 9 excerpt, PACK/T155.md.
- Q7 Does the T176 page text state a number that is out of date against the registered reader? Files: index.html:325-328 excerpt, PACK/T176.md.

## 5. Risks and unsupported claims
**What would make this plan wrong**
- Clean by item is not clean by publisher (CS:65). A pass could still carry publisher leakage. Report it as such.
- MN-DS is 2019 news; a pass there does not prove the live stream ("live news is the judge" memory). At the registered reader's 64% answered (L3675), the "about 0.70" share fails. Only landing at 700 reaches 0.695 (L1209), so the reader choice decides the result.
- Two guesses lift "right": print the two-topic guess baseline next to it. The MN-DS text licence is unconfirmed (L2753): scoring only.
- Pass B may hit a standing HOLD (D57), which was not checked (FM:130). It may also exceed the one-hour cap per window (FM:92).
- The pass rates in section 1 are my readings until MM3 Q1-Q7 and the three breakdowners agree.

**What the goals state that the data does not support**
- T152's pass line drops the citation half. Measured citation is 0 of 98 (L3725).
- T154's "beats a shuffled control" is already met (L2475), so it cannot fail. T155's "10,000 articles" has no baseline. At about 8.7 hours it breaks the cap (FM:92). Section 9's human-review line conflicts with "no human raters".
- T153's 0.03 has no basis (L4250). T176's goal is met in name, but the tally it labels is at chance (FM:61).
- T181's "every head" counts 7 trained heads; the judge list has 13 rows (JT): name the denominator. T153 to T155 depend on T152 as a card rule. In fact, T154 depends on the foundation window.
