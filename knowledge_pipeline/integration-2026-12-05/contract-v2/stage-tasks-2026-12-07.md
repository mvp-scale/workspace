# Run-time stage tasks and stage definitions (2026-12-07), spec for review

Source: served viewer data from ledger contract v2.0 and ledger tasks T203 to T209. Read-only copy for reviewers.

North star: Read a stream of short content in real time on CPU through seven stages, Read, Understand, Extract, Connect, Knowledge, World state and Decision, and keep what it states as claims with their evidence, without the data leaving the machine.
Promise: Every answer shows its sources and whether it is proved, provisional or left open; every part ships with its measured result against outside truth, or the words never measured.
Measure: Per stage: the run-time gates in quality.yaml, on public truth. Per model: the build gates. A weak result is a training event and is shown as such.

## The seven run-time stages (contract v2.0 journey)

### Read (read)
Question: What came in, from where, and may we use it?
Goal: Every item is resident text with a source record.
- Domain D09 Intake record: Each item enters once with its source, time, hash and permission
  - capability source-intake: Source intake
  TASK T203 Read: every item has a source record, in any chunking
   steps: Run verify_trace.py on one finished window, record it; Build check for adapter and permission fields (Q43); Build chunking replay check, 3 chunkings (Q31)
   acceptance: Q30: 100% of accepted items in the trace pass verify_trace.py; denominator = items in the trace; Q43: 100% of items name an adapter and a permission value; denominator = items in the trace; script to build; Q31: output sha identical across 3 chunkings; denominator = 3 chunkings; script to build

### Understand (understand)
Question: What kind of item is this?
Goal: Each item is placed by topic, function and condition, or the pipeline says it cannot place it.
- Domain D10 Item reading: Every item gets per-field readings with a confidence or an abstention
  - capability item-classification: Item classification
  TASK T204 Understand: each field reads every item or abstains
   steps: Write a per-field table from one window's saved trace; Build entry check: Read id and text hash present (Q44); Build latency tally p50 p90 p95 p99 from trace ms (Q33)
   acceptance: Q44: 100% of items carry a Read record id and text hash; denominator = items in the trace; script to build; Q32 (PROVISIONAL): each field shows coverage, abstention share and reason on public truth, bar stated before the run; denominator = fields; script to build; Q32: a field with no public truth on disk is listed unmeasured and counts as not passed; denominator = fields; Q33 (PROVISIONAL): p50 at most 300 ms and p90 at most 600 ms over all items in the trace, with no model server and no network; p95 and p99 recorded; script to build

### Extract (extract)
Question: What does the text state, and about whom?
Goal: Spans, assertions and entities point back to the exact words.
- Domain D11 Evidence record: Every statement kept can be followed to its source characters
  - capability structural-scan: Structural scan
  - capability assertion-extraction: Assertion extraction
  - capability entity-resolution: Entity resolution
  TASK T205 Extract: every span points at its exact source characters
   steps: Build offset check: quoted words equal source slice (Q34); Build entry check: Read id and hash on items (Q45); Run both on one window, report counts
   acceptance: Q34: 100% of spans and statements resolve to item id and offsets holding the quoted words; denominator = statements in the trace; script to build; Q45: 100% of items enter Extract with a Read id and text hash; denominator = items in the trace; script to build

### Connect (connect)
Question: What supports, contradicts or repeats this?
Goal: Statements are linked across items with their evidence, and the ontology changes only by rule.
- Domain D12 Connected evidence: Linked observations keep their sources, conflicts and identities
  - capability evidence-alignment: Evidence alignment
  - capability ontology-evolution: Ontology evolution
  TASK T206 Connect: links keep sources and add no duplicates on replay
   steps: Run check-consolidate.py on one window, record PASS or FAIL; Build entry check: statements carry item id and span (Q46); Build policy-case check for private evidence (Q37)
   acceptance: Q36: 0 duplicate evidence members after replay on one window via check-consolidate.py; denominator = evidence members; Q46: 100% of statements enter Connect with item id and span; denominator = statements; script to build; Q37: 0 unauthorised disclosures; denominator = policy cases; script to build

### Knowledge (knowledge)
Question: What is developing, and how has it changed?
Goal: Developments and concepts are carried across windows with stable ids.
- Domain D13 Developments: What is going on is grouped, named and carried forward
  - capability developments: Developments
  - capability concept-ladder: Concept ladder
  TASK T207 Knowledge: developments group better than the headline alone
   steps: Run check-developments-ecb.py, record the scores; Build entry check: evidence members keep sources (Q47); Build reorder check: ids survive, 0 collisions
   acceptance: Q39 (PROVISIONAL): ECB+ test pairwise F1 above headline-only on the same split via check-developments-ecb.py; denominator = ECB+ test mention pairs; expected to FAIL today; Q47: 100% of evidence members carry source statements; denominator = members; script to build; PROVISIONAL, no gate, bar proposed by the drafter: 90% of development ids survive a reorder, 0 collide; denominator = development ids; script to build

### World state (world-state)
Question: What is the state of each tracked resource now?
Goal: Each resource shows its state, its evidence and how fresh and covered it is.
- Domain D14 Resource state: A resource's state is shown only with the evidence that moves it
  - capability resource-state: Resource state
  - capability relevance-ranking: Relevance ranking
  TASK T208 World state: each resource shows state and its evidence
   steps: Run check-truth.py, record the RESULT lines; Build entry check: every edge has a source pointer (Q48); Show coverage and freshness as two separate numbers
   acceptance: Q40 (PROVISIONAL): event-peak hit rate at or above 0.80 with chance beside it via check-truth.py; denominator = resource rows; last recorded 0.205 against chance 0.206; Q48: 100% of evidence edges carry a source pointer; denominator = edges; script to build

### Decision (decision)
Question: What can we answer, and what must we leave open?
Goal: Every field answers, is marked provisional, or abstains with a reason, and every answer shows its claims.
- Domain D15 Answers: Each answer carries its outcome, reason and sources
  - capability decide-or-abstain: Decide or abstain
  - capability answer-render: Answer and render
  - capability meaning-projection: Meaning and projection
  - capability reader-state: Reader state
  TASK T209 Decision: every field answers or abstains with a reason
   steps: Build reason and producer checks on one window (Q41, Q49); Find and run the decider against the Lean cases; Build the T01 to T10 end-to-end case runner (Q42)
   acceptance: Q41: 100% of field outcomes carry a reason text; denominator = field outcomes in the trace; script to build; Q49: 100% of field inputs name a producer or not attached; denominator = field inputs; script to build; Q42: each of T01 to T10 prints pass or fail with its expected behaviour; denominator = 10 cases; script to build

## Gates by stage (contract v2.0 quality)

read:
  Q30 | accepted items with a valid source record | threshold 100% | rule | truth_source validator
  Q31 | normalised output across supported chunkings | threshold identical | rule | truth_source replay-equality
  Q43 | items entering with a named adapter and a permission value | threshold 100% | rule | truth_source validator

understand:
  Q32 | per-field scores on public truth with coverage and abstention | threshold the field's bar, stated before the run | provisional | truth_source none-PROVISIONAL
  Q33 | per-item chain latency with no model server and no network | threshold p50 300 ms, p90 600 ms; p95 and p99 recorded | provisional | truth_source none-PROVISIONAL
  Q44 | items entering with their Read record id and text hash | threshold 100% | rule | truth_source validator

extract:
  Q34 | statements that resolve to source characters | threshold 100% | rule | truth_source validator
  Q35 | strict entity F1 and relation F1 including unseen names | threshold reported; bar per truth set stated before the run | provisional | truth_source outside-gold:few-nerd-and-carb
  Q45 | items entering with their Read record id and text hash | threshold 100% | rule | truth_source validator

connect:
  Q36 | duplicate evidence members after replay | threshold zero | rule | truth_source validator
  Q37 | unauthorised disclosure in policy test cases | threshold zero | rule | truth_source validator
  Q38 | typed graph invariants on committed changes | threshold all hold | rule | truth_source validator
  Q46 | statements entering with item id and character span | threshold 100% | rule | truth_source validator

knowledge:
  Q39 | grouping F1 on ECB+ against headline only | threshold above headline only | provisional | truth_source outside-gold:ecb-plus
  Q47 | evidence members entering with their source statements | threshold 100% | rule | truth_source validator

world-state:
  Q40 | event-peak hit rate against Wikipedia Current Events | threshold 0.80, chance reported beside it | provisional | truth_source none-PROVISIONAL
  Q48 | edges entering with a source pointer | threshold 100% | rule | truth_source validator

decision:
  Q41 | outcomes carrying a reason | threshold 100% | rule | truth_source validator
  Q42 | the ten cases T01 to T10 run through all stages | threshold every case shows its expected behaviour; pass or fail printe | rule | truth_source validator
  Q49 | field inputs entering with a producer name, or marked not attached | threshold 100% | rule | truth_source validator
