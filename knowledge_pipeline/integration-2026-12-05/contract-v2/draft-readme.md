# Contract v2.0 DRAFT (queue item C2B, 2026-12-05, [S2])

Not released. The released contract is still v1.0; nothing under `.ledger/contract/` was touched. Releasing is the owner's.

## What changes against v1.0
| Part | v1.0 | v2.0 draft |
|---|---|---|
| Stages | 7 build stages | 7 run-time stages added first (Read, Understand, Extract, Connect, Knowledge, World state, Decision); 7 build stages kept |
| Domains | D01 to D08 | D09 to D15 added, one per run-time stage |
| Capabilities | 12 | 27: 15 added; each new one has a status, a truth source, files, what is measured today and goals with acceptance lines |
| Gates | Q01 to Q29 | Q30 to Q49 added for run time (Q43 to Q49 are entry gates, one per stage) |
| North star | model factory | a local CPU reader and decision system with claims and evidence (draft wording, yours to edit) |
| Method | not a file | `contract/method.yaml`: tools first, prediction before run, public truth, no human raters, amendments A1 to A6 written in |
| Tools and techniques | not listed | `contract/toolchain.yaml`: 350 rows from the inventory (163 playbook, 86 stage code, 101 kit, checks and proofs) |
| Enforced ledger rules | 25 day-one rules | unchanged (`contract/rules/ledger.yaml` is a byte copy) |
| Gold and agreement | two independent raters | public truth with licence; model agreement is called agreement (no human raters) |

## How new capabilities stand today
Statuses are the session's reading, not a ceremony verdict. `PROVISIONAL`: source intake, structural scan, evidence alignment, ontology evolution, concept ladder, decide or abstain, answer and render. `weak` (measured and below its bar, or unproven): item classification, assertion extraction, entity resolution, developments, resource state, relevance ranking. `none`: meaning and projection, reader state. No new capability is `proved`.

## Check (pass line L3378)
    python3 integration-2026-12-05/contract-v2/build_draft.py
    python3 integration-2026-12-05/contract-v2/check_draft.py <empty scratch folder>
The copy of the research ledger with the draft released as v2.0 passes `verify` and `check` (3378 lines, 187 tasks, 75 warnings; the real ledger under v1.0 shows the same 75). All 27 v1.0 ids present; every run-time stage has a goal with acceptance lines; 163 of 163 playbook rows carried; 0 old-frame words in journey, capabilities, quality and north star. On the same copy a task naming the new capability `evidence-alignment` was accepted and one naming a made-up capability was refused.

This checks structure and replay. It does not check that any acceptance line is the right bar.

## Bars: where they come from
- Taken from playbook 00 sections 12 and 14 or from a recorded ledger line (cited in the line).
- Marked `provisional` where no bar has a basis: per-field accuracy, speed, entity and relation F1, developments, resource state, and every "no bar yet" acceptance line.
- No new threshold was set from today's results.

## Bars still without a settled number
| Gate or line | What exists today | What a number needs |
|---|---|---|
| Q32 per-field accuracy | recorded bars for sentence function (AUC 0.85) and factuality (balanced accuracy 0.80), L2795; both unmet | a stated bar and truth set per remaining field; time and novelty have no model |
| Q33 speed | 300 ms and 600 ms budget (L2898) | a repeat on an unshared machine, with p95 and p99 |
| Q35 entity and relation F1 | Few-NERD 0.713 coarse, 0.566 fine (L2883); CaRB 0.563 (L2863) | an unseen-name split and the official claims scorer |
| Q39 developments | relative bar: above headline only | none; unmet |
| Q40 resource state | 0.80 (L2885); at chance | a resource list from the pipeline's own sources |
| Ontology, identity, contradiction, concept placement | no outside truth on disk | a public truth set with a usable licence |

These stay `provisional`. No number was made up to fill them.

## Open choices for the owner at release
1. North-star wording (`contract/north-star.yaml`).
2. Stage names and order: run-time stages listed before build stages. The ready list sorts by this order.
3. Capability confirmation: `confirmed` is empty on every capability, as in v1.0; yours to set.
4. Whether relevance ranking, meaning and projection, and reader state stay `later`.
5. The stage form (B4). (a) Run-time stages listed in the journey, as built, no kit change, stage ids disjoint from the build stages (`journey.yaml`). (b) A `component` field on tasks instead, which needs the ledger kit patch that was dropped at L3294.

## The plan's 15 components and where each went (G4, session's reading)
| component (specs/component_cards.json) | C2B capability | note |
|---|---|---|
| source-intake | source-intake |  |
| field-crosswalk | older consumer, reference only | one crosswalk row per engine key (B1, L3372) |
| router-decider | decide-or-abstain |  |
| heads | item-classification |  |
| evidence-record | assertion-extraction |  |
| identity-join | entity-resolution |  |
| consolidation | evidence-alignment |  |
| sighting-store | evidence-alignment | repeat-sighting counts; the store itself is T195, not built |
| developments | developments |  |
| ladder | concept-ladder |  |
| concepts | concept-ladder |  |
| resource-state | resource-state |  |
| pointers | answer-render | pointers on answers |
| contract | not a pipeline capability | the plan's own tooling |
| ledger-kit | not a pipeline capability | the plan's own tooling |
13 map to a C2B capability or to older consumer reference only; 2 (contract, ledger-kit) are the plan's own tooling and are not pipeline capabilities, so they are stated here and not forced into one.

## Left out on purpose
- The 12-03 draft's engine crosswalk, engine tolerance gates and its three engine-related switches (L3372).
- Enforcement changes (D63, D64 keep acceptance and steps as warnings): they need a change to the ledger kit, not only to the contract.
- The five parked owner asks (T152, T176, T179, T182, T195).

## Known limits
- `toolchain.yaml` rows are copied from helper inventories; a blind check of 20 inventory rows found 10 supported, 10 partly, 0 wrong. Open the source before quoting a figure.
- Some new capability files list run-path code that still reads files from the older consumer (resource list, condition and seed files); see `inventory.md`.

## Review
MM3 hosted (our draft files only, no article text). MM3-0910: nine yes/no checks passed, readiness rated major gaps (p 0.70). MM3-0911: failed on no entry gates, unnumbered bars and no named confirmer, biggest gap bars without numbers (severity high, p 0.90). Then added: entry gates Q43 to Q49, a real threshold on Q42, the table above and the confirmation line. Unnumbered bars remain.
