# Voter B (EVIDENCE) [S2], 2026-12-05. L#### = line of knowledge_pipeline/.ledger/ledger.jsonl (`sed -n Np`). Paths relative to knowledge_pipeline/.

T152. BLOCKER: no truth set in the Domain vocabulary that supports the 0.90 bar; L2548/L2559/L2597 wait on owner Q1 (MN-DS scoring) and Q2 (goal), and I found no answer on T152.
OPTIONS a DO NOW: add bundle ids to Domain/Area/Function answers on a copy of analyze2.py (no cut-off change; cannot close the task). b WAITING on a truth set and the owner's goal words. c OWNER: ask MN-DS scoring for this use (risk: low score read as product accuracy).
PICK b: block "WAITING on a human truth set that maps to the Domain labels, and on which goal defines correct (L2597 Q1, Q2)".
DATA: `sed -n 2724p`: on MN-DS fresh2 (1,352) Domain top-1 vs human 0.424 via primary map; best gated 0.708 at coverage 0.283. L2548: against Sonnet labels it is only agreement. T152 has no start/step line (grep '"task":"T152"').
UNDO: start the task again. WRONG IF: a later owner line answers Q1/Q2, or a Domain-vocabulary human set is on disk. UNTESTED: the T151 bundles as citations; MM3 not run by me on any item.

T181. BLOCKER: 2 of 7 trained heads have no judge on disk, 1 has unknown licence, and none of the other 4 is judged in full.
OPTIONS a DO NOW: record step 1 from t181-judges/judges.tsv and write step-2 pre-registrations (ledger lines only) for the 4 licensed judges, each labelled proxy/partial, gaps marked "none". b WAITING on new public sets. c CLOSE: no, the acceptance is unmet and L2100 requires it for admission.
PICK a: start it, record the head list, pre-register the partial judges, claim no pass, then block "WAITING" on judges for the uncovered heads.
DATA: `cat integration-2026-12-05/t181-judges/notes.md` (13 rows: 4 licensed, 1 unknown, 2 none); L3205 (prediction MISS); L3227 (proxy never a pass bar).
UNDO: superseding note. WRONG IF: a listed judge's licence file does not allow internal scoring (MN-DS and GeoNames have no licence file on disk). No outside score has been run for T181.

T189. BLOCKER: the task is needed only under shape B; the working choice is shape A.
OPTIONS a WAITING on the contract release confirming A. b CLOSE: drop (plan text stays; refiling as new is possible). c DO NOW: patch 33 files anyway (no use under A).
PICK a: block "WAITING on the contract release (T201) confirming shape A; drop then, reopen only if B".
DATA: plan I3b owner_needs "decision 1 = B" (`sed -n '/id: I3b/,/id: I3c/p' integration-2026-12-03/plan/ledger-task-list.yaml`); L3233 shape A 3/3, nothing applied. A is a team note, not a D-line of owner words.
UNDO: start. WRONG IF: the owner picks B at release. UNTESTED: the count 33 (not regenerated).

T190. BLOCKER: same as T189; the freeze guard is for shape B only.
OPTIONS a WAITING on release confirming A. b CLOSE: drop. c DO NOW: build guard on a copy (unused under A).
PICK a: same block text as T189.
DATA: task plan line "owner_needs=decision 1 = B" (data-pack, L3075 task); L3233; integration-2026-12-05/queue.yaml:67 "freeze guard (shape B only)".
UNDO: start. WRONG IF: A's rollback turns out to need frozen.yaml. Note: queue.yaml:68 makes T191 depend on T188 (dropped, L3294) and T190; under A that dependency must be restated, not silently satisfied.

T191. BLOCKER: there is no final v2.0 draft (north-star words T182, then carry list T187); L3233 also says no more rehearsals.
OPTIONS a WAITING on T182 then T187. b DO NOW: third rehearsal (conflicts with L3233, would not meet acceptance 1). c CLOSE: no, the final run is the pre-condition of T201.
PICK a: block "WAITING on T182 words and the regenerated carry list (T187); then one final dry run on copies".
DATA: L3173 HIT 19/0, "Not final"; L3297 (T187 WAITING on T182); `sed -n 3233p`.
UNDO: start. WRONG IF: a final draft already exists without the north-star words. UNTESTED: run on today's ledger (3,305 lines, `wc -l`); I3a will not be in the kit (T188 dropped), so whether L3173's "needs I3a" still applies must be stated before the run.

T195. BLOCKER: it edits the live writer slow_consolidate.py with no HOLD lift by name; the rehearsal does not prove correctness.
OPTIONS a WAITING on the live-code yes and decision 4 log path. b DO NOW: on the copy script, find a language source and make the guard's handling of "unknown" explicit. c OWNER: ask the lift now (writer error could alter sealed counters).
PICK a: block "WAITING on HOLD lift 'slow_consolidate.py writer'; language source unresolved".
DATA: L3191/L3193 (8/8 circular; language unknown 31195/31195; guard inert); my read of runs-e2e-101/trace/a/*.json: article_line has no language value in 464 of 464 (python3 -I over lang, language, input.language); L3092 (D58) keeps live pipeline changes behind their own yes.
UNDO: start. WRONG IF: D61 (L3241) is read by the owner to cover this HOLD; or the queue database holds language (not checked). 21 gates and timing not run.

T196. BLOCKER: I7 (T195) not done, and live code (developments_v0.py, ladder_v0.py) is held.
OPTIONS a WAITING on T195 and the live-code yes. b DO NOW: known-stories rehearsal on copies of e2e-3 then e2e-4 (47 shared stories; tiny, nested). c CLOSE: no.
PICK a: block "WAITING on T195 and HOLD lift by name".
DATA: L3192 (known-stories half NOT TESTABLE, 101/102 share 0; first_seen by construction); L3201 (nested pair only); queue.yaml:83.
UNDO: start. WRONG IF: developments can read a store without I7. UNTESTED: byte equality of cached/uncached on both piles.

T197. BLOCKER: refactor of live_trace.py/live_trace_v4.py needs HOLD lift 'live_trace config refactor'; no replay before/after exists.
OPTIONS a WAITING on that lift. b DO NOW: flag inventory and refactor on a scratch copy, replay 10 ids there. c OWNER: ask lift (the bench loads live_trace lazily, simulation/server.py raw mode).
PICK a: block "WAITING on HOLD lift 'live_trace config refactor'".
DATA: queue.yaml:84 needs gate:live-change; L3092; my grep of environ reads in projects/world-state/live_trace.py + live_trace_v4.py gives 16 names, no chain_config.json (`ls`); `ps` shows bench PID 2912166 up. No T197 note beyond filing.
UNDO: start. WRONG IF: the team's D61 yes is ruled to cover a git-revertible refactor. UNTESTED: other env-read forms; verify_trace --replay on 10 ids.

T201. BLOCKER: contract release is the owner's, and it is not yet askable: north-star words (T182), carry list (T187), final dry run (T191) are missing.
OPTIONS a WAITING on T182, T187, T191, then owner release. b OWNER now (premature; a release cannot be edited). c CLOSE: no.
PICK a: block "WAITING on T182, T187, T191; then the owner's release word".
DATA: L3269 (T182 needs only the north-star words); L3241 (release stays with owner); L3092: decisions 1,2,3,5 unrecorded, later answers are DECISION-LAYER notes (L3226, L3233, L3235), while acceptance wants D-lines.
UNDO: start. WRONG IF: owner releases without the draft words. Stale: acceptance says 3,066 lines; ledger has 3,305.

T202. BLOCKER: nothing to verify until T201 is done; poller resume needs an owner yes.
OPTIONS a WAITING on T201. b DO NOW: refresh stale expected values in a note. c CLOSE: no.
PICK a: block "WAITING on T201 (release), then owner yes to resume the poller".
DATA: queue.yaml:91 depends_on T201; acceptance 2 names T176-T179 re-asks, but T177 and T178 are done (L3261, L3265), so that row may be unmeetable as written; do not rewrite it after results, record a miss or amend before the run.
UNDO: start. WRONG IF: runbook section 7 can be run without a release (not opened by me).

ORDER: T181 now (list + pre-registrations); owner words on T182 -> T187 -> T191 final run -> T201 release -> T202; at release drop T189/T190 if A stands. Separately, on a named HOLD lift: T195 -> T196; T197. T152 when a truth set and goal exist.
