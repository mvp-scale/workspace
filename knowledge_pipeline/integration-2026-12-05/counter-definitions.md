# CDEF: repeat-store counters, one definition each, and the 8 disagreements (2026-12-05, [S2], T195)

Copies only (`projects/world-state/runs/pulse/q-t195-copy/`). No live file, no code under test and no T195 block changed. Round I7 is not run or scored.
Command: `/workspace/models/embed-zs/.venv/bin/python scripts/cdef_explain.py` (numbers: `cdef-explain.json`). Prediction L3340.
This explains why the two readers differ. It is not an independent check and does not show that any counter is accurate: the walk takes the slot join map and source groups from the window's own `knowledge.json`.

## Proposed definitions (agent proposal, PROVISIONAL, not decided)
Taken from the rules the sealed counters already apply (`slow_consolidate.knowledge` docstring, `consolidate.py`).

| Counter | One definition |
|---|---|
| new | Distinct fact slots in the window's store: claim records, subject-equals-object claims dropped, keys the fact join puts together counted once. |
| reinforced | Fact slots with 2 or more distinct owners, after wire copies and same-story copies are collapsed to one source (`publisher-owners.json`). |
| contested | Fact slots on a side of a kept contradiction pair: two different slots, same anchor (or the attributed-speaker rule), both dated and ordered; a status pair only when dead is later reported alive. |
| bridging | Capability nodes of `consolidate.capability_layer` (closed chain list plus open verb-object pairs with 2 or more independent publishers) whose articles fall in 2 or more Areas. |

## The 8 disagreements
G4 reader = `t195_sighting_independent.py`; Log = distinct ids per counter computed from the sighting log (not its row count; equals the sealed counters).

| Window | Counter | G4 reader | Log | Why they differ | Unexplained |
|---|---|---|---|---|---|
| 101 | new | 11994 | 11447 | 74 self-loop claims dropped (11920); 860 keys folded into 387 slots | 0 |
| 102 | new | 16206 | 15450 | 98 self-loops dropped (16108); 1184 keys into 526 slots | 0 |
| 101 | reinforced | 66 | 193 | self-loops out: 63; slot join adds 161 (224); copy/same-story collapse removes 31 | 0 |
| 102 | reinforced | 133 | 250 | self-loops out: 131; join adds 221 (350); copy collapse removes 93, one-owner rule 7 | 0 |
| 101 | contested | 1 | 0 | the one edge joins two readings of one fact (self pair) | 0 |
| 102 | contested | 3 | 2 | one self pair dropped; one outcome pair kept (2 sides) | 0 |
| 101 | bridging | 9 | 157 | all 9 shared; of 148 log-only: 124 open verb-object pairs and 13 closed-list ids absent from the G4 capability nodes, 11 G4 nodes where the log has more areas | 0 |
| 102 | bridging | 16 | 246 | all 16 shared; of 230 log-only: 184 open pairs and 23 closed-list ids absent from G4, 23 G4 nodes with more areas in the log | 0 |

"Unexplained 0" for bridging means every log-only and G4-only id fell in a named class; the classes are not themselves re-derived by a second method.

## What this means for round I7
- The disagreements trace to rules the two readers apply differently. The log reproduces the sealed counters on 8 of 8 (`q-t195-copy/result.json`, L3338 run), but that is a replay through the same code, so it does not show the log or the rules are right.
- The slot join creates most of reinforced (161 of 193 and 221 of 250 at most come through it). Its correctness decides that counter, and no reader here tests it.
- Bridging is mostly open verb-object pairs, which are all PROVISIONAL.
- An independent I7 check needs: the definitions above agreed, a second reader written from the text alone, and a separate test of the join (a sample of merged slots judged against a trusted source). None of these is done.

## Check
Blind Haiku check (2026-12-05): log counts and slot figures (387/860, 526/1184) match; it did not run the G4 reader. It reported the self-loop counts (74, 98) as not reproducible (it found 0). Main-session recount with separate parsing of the copied stores: 74 and 98 claim keys have subject equal to object, and the walk after dropping them equals the sealed `new` set exactly (11447, 15450; symmetric difference 0). The numbers stand; the checker's 0 was not reproduced. Its two wording objections are applied above.
