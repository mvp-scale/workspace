# Engine page: consolidation gaps (2026-12-08)

**(a) Why the page exists now:** the page job was decided 2026-12-08 (ledger L3848, 3 of 3 voters, per def.txt): "what does each capability of the chain produce and is it checked against outside truth". Brief section 1 (tabs-redesign-brief-2026-12-08.md, section 1) says the old engine card is reference only ("Engine: No", not merged).

**(b) Decisions a reader can make from the front** (new.js line numbers from the extract):
- Are the run-time gates passing, N of M (new.js:18), and the build-loop gates (new.js:19)?
- Did each chain step run on the latest window, and which ones did not (new.js:20, 41-47)?
- Did the engine change between windows 104 and 105 (new.js:14-16)?
- Which outside-truth gates miss their bar (new.js:55-56)?
- Which BitMob models have outside truth and which are adopted (new.js:34, 36)?

**(c) Original elements (def.txt section 1.1)**

| Original element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 banner "Older consumer, reference only" | FOLD | new.js:61 `olderFold('Older Engine record, 2026-11-12 (reference only)', ...)` | no: the fold label says reference only |
| E2-E6 title, Ready line, field strip, Ready rule, plain card | FOLD | new.js:61; viewer.html:966-1114 `engineOld()` holds "Ready:", "Ready rule" | no: value is the old-engine question only |
| E7 Typical read p50/p95 tile | FOLD (tile); FRONT partial: median ms per chain step | new.js:44 `a.p50` inside the per-stage details rows | no: live per-step speed replaces it |
| E8 Memory in use | FOLD only; front line promised by brief is absent | `grep -i memory new.js`: no hit; engineOld has "Memory in use" | YES: "how big is a read" has no front answer |
| E9 Hardware (CPU only, load seconds) | FOLD; front has only "load seconds: not served yet" | new.js:57 | YES, with E8: "CPU only" is gone from the front |
| E10 Fields you can rely on (counts) | FOLD | new.js:61 | no |
| E11 Speed caveat (stalls) | FOLD | engineOld has "stall" | no: it qualifies the old measure |
| E12-E17 layers, field rows, reach, consensus, fit, verify tables | FOLD | new.js:61 | no: value says no pipeline question |
| E18-E19 assumptions, third-system notes | FOLD | new.js:61 | no |
| E20 Scored against consensus | FOLD | new.js:61 | no |
| E21 Next decision card | FOLD | new.js:61 | no: value says no pipeline question |
| E22 What changed (41) | FOLD | new.js:61 | no |
| E23 Glossary | FRONT | new.js:60 `Object.entries(TERMS)` | no loss; see gap 3 |
| E24 How it works, E25 What we tried | FOLD | new.js:61 | no |

Counts over the 25 elements: FRONT 2 (E23 in full, E7 partly), FOLD 23, MISSING 0 as whole elements. E8 and E9 are FOLD, but the front parts the brief promised are missing.

Value questions from def.txt: "Is this the pipeline?" (E1) is answered by the fold label. "How good is the older field reading?" is FOLD only, which the value text says decides nothing for the pipeline. "How fast and how big is a read on CPU?" is answered on the front for speed only, by live median ms (new.js:44). Size and hardware are FOLD only.

**(d) Subtitle consistency: NO.**
- Old shell subtitle, rendered under the title (viewer.html:1343, drawn at viewer.html:1344-1345): "What the CPU engine can extract, how far it has come, and what we tried."
- Page job (def.txt): "what does each capability of the chain produce and is it checked against outside truth".
- New lede on the front (new.js:53): "This page answers: how the BitMob models are built and how the chain that reads news runs them, whether each part works, and what moved since the last round."
So the page shows two statements, and the shell one is the older consumer's frame ("how far it has come", "what we tried").

**(e) REAL GAPS**
1. Memory and CPU-only hardware have no front answer. def.txt 1.3 promised a front line ("not measured on the seven-stage chain"). new.js has no such line; new.js:57 has only "load seconds: not served yet". MM3-0001 probes 2 and 3 both answered no. The "how big is a read" question is lost from the front.
2. Shell subtitle is stale and contradicts the page job (section d). Evidence: viewer.html:1343.
3. Deviation, not a loss: def.txt 1.3 says the older-only terms (Krippendorff bands, Snorkel, Sonnet vs Haiku) stay inside the fold. new.js:60 renders all of TERMS on the front; viewer.html:446-458 defines those terms.

Checked and not gaps: E1, E2-E6, E10-E22, E24-E25 (value says no pipeline question, and the fold keeps them); E11 (caveat on the old measure).

**MM3 check:** MM3-0001 (`mm3local class`, quick, run once after a dry run; decisions 10-11 added because the tool requires them and they do not count toward the nine). Gate fail on all three concern categories, as expected. Answers:
- Q1 read time in ms: no (p 0.11). Q2 memory: no (p 0.03). Q3 CPU-only hardware: no (p 0.06).
- Q4 Ready line: no (p 0.02). Q5 field counts: no (p 0.05). Q6 stall caveat: no (p 0.04).
- Q7 next decision card: no (p 0.02). Q8 what changed (41): no (p 0.03). Q9 always-guess baseline: no (p 0.01).
- Q10 how many of nine on the front: few (p 0.50). Q11 where non-front elements go: fold (p 0.91). Consensus STRONG.

**Split:** Q1. MM3 says no. My reading is a partial yes, because median ms per step is on the front (new.js:44) inside a closed row, but that is not the old typical-read tile. Other answers agree with my reading.
