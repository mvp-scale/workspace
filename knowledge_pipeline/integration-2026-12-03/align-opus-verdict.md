# Adjudication: contract Live tab (:18766/#live) vs story/agent reader page (:8100/mockups/knowledge-raw)
Session [O, effort level unknown: ~/.claude/settings.json has no effortLevel key]. Read-only. 2026-12-03 ~21:20Z.
Terms: "contract" = knowledge_pipeline/.ledger/contract/v1.0 (journey, quality gates Q01-Q29, 12 capabilities). "Page" = knowledge-raw/index.html plus status.json and bench :18770. "Record" = research ledger knowledge_pipeline/.ledger/ledger.jsonl (3066 lines). "G0-G6" = playbook 00 section 2 gates. "My reading" marks inference, not evidence.

## 1. Spot-checks (done myself)
| Claim (swarm) | Result | Evidence |
|---|---|---|
| Contract journey is a lifecycle for ONE model; no reading/knowledge concepts | CONFIRMED | journey.yaml:1 "lifecycle for one model"; grep knowledge/consolid/assertion/ladder/develop/concept/world/extract/connect/understand over journey, quality, north-star, release, capabilities/, rules/: only hits are the name "Knowledge pipeline" (north-star:2) and "read"/"Q28 one CPU thread" (quality:39,42,46) |
| Page has 7 STEPS; steps 5-7 rendered by sK, s5, s6 | CONFIRMED | index.html:162 STEPS; :256 `f=[null,s1,s2,s3,s4,sK,s5,s6]`; sK :573, s5 :545, s6 :553 |
| status.json generated 2026-11-26T00:52:24 at L3031; ledger at L3066 | CONFIRMED | status.json keys generated_at, ledger_last; ledger has 3066 lines |
| status.json "story" has 6 steps, no Knowledge; Knowledge badge = file exists | CONFIRMED | status.json story = Read, Understand, Extract, Connect, World state, Decision; check-alignment.py:403-405 hardcodes them; sections.knowledge is only a label string (check-alignment.py:418); knBadge index.html:185 "live" iff knowledge.json exists |
| Knowledge rows in status.json describe staged areas c1/mix, not the 464 window | CONFIRMED | rows kn_* cite c1/mix (L2955-L2962); no row for ladder, developments, concepts, coverage-per-word |
| status.json lists T172, T174 as waiting; lacks T179, T180 | CONFIRMED | status.json needs_you T171-T178; viewer attention now T171, T173, T175-T180 |
| concepts 444 vs 1,065 | CONFIRMED, but two different objects | /api/raw/window counts.concepts 444 (= 412 IPTC nodes used + 32 ours, raw-units.py:189); /api/raw/concepts?src=window 1,065 concept cards. Same word, different thing |
| capabilities 168 vs 278 | CONFIRMED, cause not traced | window counts.capabilities 168 (raw-units.py:182 sum of per-article lists); /api/raw/knowledge funnel.capabilities 278 |
| health.py counts owner waits only if text starts "Blocked" | CONFIRMED, and the same bug is in loop_beat.py | health.py:40; loop_beat.py:12; all 8 attention rows start "NEEDS YOU"; Live health row reads IDLE "nothing waited on", improvement-loop row "Owner: 8 blocked task(s): ." (empty list) |
| improvement-loop row mislabelled T180, data 3 weeks old | CONFIRMED | loop_beat.py:9 takes task of last "start" line; runs/pulse/progress.json mtime 2026-11-10 14:29 |
| T158 has stage/domain/capability empty | CONFIRMED | /data tasks: T158 in_progress None/None/None; T179, T180, T173 also None; T10 = train/D05/student-training; T42 = define/D02 |
| Tasks without a stage | 84 of 166 CONFIRMED (C, D); B's "82 have a stage" agrees; A's "78" NOT reproduced (likely a different field test) | python over /data tasks |
| L3059 voids PASS labels at L3031/L3035 | CONFIRMED | L3059 text "the 'PASS' labels at L3031 and L3035 are superseded by L3036" |
| Engine tab says consolidated knowledge is "later phase" | CONFIRMED | /data engine: field "consolidated" later:true, status "later phase" |
| Playbook 00 s18 item 9 "Items 2 to 8 are not built" | CONFIRMED text; "stale" is C's reading (two_clocks, independence rows show partial builds) | 00 line ~557 |
Not re-checked by me: B's per-row L-number checks, D's "26 rows, 0 missing", C's 406/464 and 4/2-day figures, monitor_pages.py staleness list, Reading gates page grep. I found no swarm claim wrong except A's 78.

## 2. The hypothesis, answered
"They align all the way until Knowledge" is the wrong frame, but the conclusion "Knowledge is least aligned" is right.
- The two surfaces measure different objects. The contract (and Live tab, which is a process heartbeat over it) tracks the life of ONE trained model: Frame, Define, Teach, Train, Prove, Ship and watch, Learn. The page tracks ONE article through a reading flow. They are two axes of a grid, not two ladders that should match rung for rung (my reading). Playbook files show the same split: README chapters 01-10 = the contract lifecycle; 00 section 2 G0-G6 = the reading flow.
- Where they DO align: wherever a page stage contains a trained model, that model is a contract "one model". Today only one is recorded that way: Understand <-> Train/Prove (T10, D05 student-training; engine card BitMob Expert 1 v6b; Q25-Q28 field agreements, L773). Read is loosely near Teach/D03 Item pool (training intake, not live intake). Running the page at all is "Ship and watch" in spirit, but no record says so.
- The alignment the owner probably sees is the page against ITS OWN record: page stages 1-4 <-> G0-G5 <-> status.json rows <-> check-*.py <-> T158 SCORE lines agree with each other (B). That internal chain is what breaks at Knowledge.
Why Knowledge is worst, split by cause:
| Cause | Read | Underst. | Extract | Connect | Knowledge | World st. | Decision |
|---|---|---|---|---|---|---|---|
| (a) no contract home | yes | partial | yes | yes | yes | yes | yes (half nearest Q25-28) |
| (b) inconsistent inside page | low | med (status g3_area unmeasured vs L773 0.915) | low (claims 65/108/132 = funnel stages) | med (tag "unmeasured" vs measured rows) | HIGH (444/1,065; 168/278; badge = file exists; not a status step) | med (20.5% from another window, no PROVISIONAL label) | HIGH (mixes G3b+G6; "decision" means 4 things) |
| (c) stale record | 1 wk | 1 wk | 1 wk | 1 wk | WORST: rows predate ladder/developments/concepts; PASS voided by L3059 still shown; Engine tab "later phase" | 1 wk | 1 wk |
| (d) vocabulary collisions | none | Domain/Area (00) vs domain (contract) | none | none | WORST: 5 level schemes; Area, Domain, Capability, concept collide | G5 label wrong (G5 = Evolve) | "decision" x4 |
So on (a) Knowledge ties with every stage except Understand; on (b), (c), (d) it is the worst, with Decision close behind. Structural reason (my reading): consolidation is mostly rules and clustering, not one trained model, so a one-model lifecycle contract has least to say about it.

## 3. Alignment map
| Page stage | Playbook gate | Code | Check/gate | Ledger record | Contract home | Viewer/Engine tab/Reading gates | Verdict |
|---|---|---|---|---|---|---|---|
| 1 Read | G0 (+journal) | live_trace build_text, windows, journal | check-durable, check-raw-complete, check-parts | T158 L2782, L2848, L2898 | NONE (D03 Item pool is training intake) | no / no / no | Aligned inside page; not in contract |
| 2 Understand | G3a/G3b | area_function, topic_landing, condition, decider | check-flow, check-parts, decider Lean 160 | T158 L2850, L2895; T10, L773; T42, T173 | Train/D05 student-training; Prove/gate-scoring Q25-Q28 | yes (task T10) / yes (BitMob Expert 1) / partial | PARTLY: only real bridge; different metrics and truth sources |
| 3 Extract | G1-G2 | scan_dates, span_rules, ner_fewnerd, claims_v1 | g2_ner MET L2883; g2_claims MET L2863 | T158 | NONE | no / no / no | Aligned inside page (page claims tag stale) |
| 4 Connect | G4-G5 | g4-align.py, slow consolidate | check-contradictions, check-evolve, check-consolidate | T158 L2796, L2900, L2954-2962 | NONE | no / no / no | Aligned inside page; page tag says "unmeasured" |
| 5 Knowledge | G4-G6 + 00 s8, s18; 00.1 | slow_consolidate, developments_v0, ladder_v0, concepts_v0, educate | check-ladder(-page), check-developments(-ecb) FAIL L3039-43, check-concepts, check-coverage-per-word FAIL L3066; only kn_* reach status.json | T158 (332 lines), D56 L3029, D57 L3037, L3036, L3059; T179, T180 | NONE | no / "later phase" / no | NOT ALIGNED anywhere: not a status step, counts collide, PASS voided |
| 6 World state | 00 s10, s18.6 (status says G5: wrong) | ledger_split, resource_truth | world_* rows, no G-number | L2707-L2744, L2848, L2885; T171, T175, T176, T178 | NONE | no / no / no | PARTLY (record exists; quality undefined; owner-blocked) |
| 7 Decision | G3b + G6 | decider, slow_clock, educate, direction_v1 | g3_decider met; g6_educate PROVISIONAL | T42, T172, T173, L2882, L2962 | nearest Q25-Q28 for per-field half | partial / no / no | NOT ALIGNED (one word, four meanings) |
Live tab rows (health, improvement-loop, poller, sweep) belong to no page stage; none reports Knowledge work.

## 4. Ranked fixes (smallest first)
| # | Fix | Tag | Cost | Reversal | Makes consistent |
|---|---|---|---|---|---|
| 1 | Ledger note recording: two axes (lifecycle x reading flow), the map above as "my reading", A's/C's count findings, and that L3059 voids status.json PASS | pure record | minutes | superseding note | ledger <-> viewer <-> owner's mental model |
| 2 | health.py:40 and loop_beat.py:12 count attention rows of kind block / "NEEDS YOU", not only "Blocked" | tooling bug | 2 lines | git revert | Live tab <-> viewer attention (IDLE becomes WAITING on 8) |
| 3 | loop_beat: show progress.json age; take task from the loop's own task (T42) not last "start" line | tooling bug | ~5 lines | git revert | Live tab <-> ledger (no false T180) |
| 4 | Regenerate status.json with check-alignment.py. Note: it will exit 3 on the who-did-it 0.9306->0.9296 regression; the drop must be shown, not --accept'ed without the owner | tooling run | 1 command | status-prev.json kept | page <-> ledger for T172/T174, needs_you, ages |
| 5 | check-alignment.py: add Knowledge as a story step with rows for ladder, developments(-ecb), concepts, coverage-per-word; relabel World state gate (not G5) | tooling + page reads it (HOLD may apply if page code must change) | ~30 lines | git revert | page step 5 badge = quality, not file existence |
| 6 | Engine tab card: consolidated knowledge "later phase" -> PROVISIONAL running, via the proper card path (never bare `cp.mjs engine`) | record fix | small | new card record | Engine tab <-> page |
| 7 | Page labels: "ontology concepts used" vs "concept cards"; one capabilities source; Connect/claims tags read status rows | page change, HOLD (GO.md line 1, D57 L3037) | small | git revert | page internal (b) |
| 8 | T158 title/acceptance vs 00.1 work: open a task for 00.1 or retitle, so the 332 lines have a findable owner | record fix, owner-visible | small | note | ledger <-> 00.1 line 3 |
| 9 | 00.1 Phase 1 PASS rows and 00 s18 item 9: dated addendum only | doc, owner yes required | small | addendum | playbook <-> ledger L3059 |
| 10 | Contract v1.1: a bridge section mapping lifecycle stages to G0-G6/page stages; a home (domain/capability) for consolidation; resolve "domain/capability" vs 00 "Domain/Area/Capability"; fold A1-A6 and D55 (L3010) | contract amendment, owner yes | medium | stays at v1.0 | contract <-> page (cause a) |
| 11 | Blocked on owner: T179 ask 1 (which flow is off) and ask 2 (layer mapping) decide Knowledge naming and placement; T180 developments grouping; T178 weights (World state, educate); T171/T175/T176 (World state); T173 (Understand condition). T177 does not affect alignment | owner answers | owner time | n/a | Knowledge, World state, Decision (b, d) |
Must NOT change: contract v1.0 files in place (new version only); playbook 00 and 00.1 except by dated addendum with owner yes; the HOLD on the page (GO.md line 1); no new join system or new page; no --accept of the ratchet drop without the owner.

## 5. Where Knowledge fits the wider goal
00 s18.1: "One unified knowledge system. The World engine is one consumer." s18.2: shared core (cascade, fragments, anchors, merged edges with counts, s9 promotion gates) with two views: the world-model view (Macro Pulse) and the knowledge view. So Knowledge is the core, not stage 5 of 7: World state is the world-model view and Decision/educate is the knowledge view, both reading the core (my reading of s18). The contract covers the per-article reader (Understand) that feeds the World engine consumer; it covers nothing of the core that s18 names as the purpose. That gap, not the page's ordering, is the main misalignment for the owner's goal.

## 6. Limits
- No browser: the Live tab and page are judged from /data, status.json, bench JSON and source, not rendered screens.
- Bench counts are for window runs-e2e-101 (464) only; e2e-102 (904) not checked.
- 168 vs 278 root cause not traced (different sources in raw-units.py vs knowledge.json).
- The grid/two-axes framing and the stage-to-gate mapping are my reading; nothing in the record states them.
- No MM3 run was made; verdicts are from direct file and API checks plus the four Sonnet reports.
- Several swarm figures (section 1, last line) were taken on trust.
