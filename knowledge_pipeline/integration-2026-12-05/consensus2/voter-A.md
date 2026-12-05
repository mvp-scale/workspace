# Voter A [S2], lens: THE GOAL. Independent; no other voter file read. L#### = .ledger/ledger.jsonl; P = knowledge_pipeline/.
Picks: T152 WAITING, T181 DO NOW, T189 WAITING, T190 WAITING, T191 WAITING, T195 OWNER, T196 WAITING, T197 WAITING, T201 WAITING, T202 WAITING

## T152
BLOCKER: no permitted outside truth for Domain precision, and "what counts as correct" (Q2) is unanswered.
OPTIONS a) DO NOW: cut-off curve on held-out Sonnet labels, labelled agreement (cannot meet 0.90 acceptance). b) WAITING: owner words on Q2 plus a Domain truth. c) CLOSE: drop P3 (loses the evidence-citing, abstaining answer).
PICK: b, block "WAITING on your answer to what correct means (Clef or outside truth) and a Domain truth source; MN-DS is topic layer only".
DATA: `sed -n '2608p;2724p' .ledger/ledger.jsonl` (D49: not Domain, Q2 open; head Domain top-1 vs human 0.424). UNDO: unblock. WRONG IF: a later line grants Domain truth or answers Q2.

## T181
BLOCKER: only 4 of 7 trained heads have an on-disk judge, none judged in full; the rest have no public truth.
OPTIONS a) DO NOW: one new table, head by head: cite existing permitted scores (MN-DS topic, D49), run CPU scoring-only on SENTiVENT for the dial direction and job_security rows, mark the others "no judge"; no fetch, no training, no CheckThat/MAVEN. b) WAITING on needs-you ask 2 (truth where none exists). c) CLOSE (loses the admission gate for heads).
PICK: a, with prediction first, then block the remainder "WAITING on ask 2"; do not mark done.
DATA: `cat integration-2026-12-05/t181-judges/judges.tsv`; L3205; `head -c 600 projects/world-state/runs/pulse/anchor_mnds_fresh_v6b-student.json` (n 1600, lenient top-1 0.676; confirm it matches the registered head before citing). UNDO: new files only; correcting note. WRONG IF: SENTiVENT terms or an owner line forbid this scoring, or every permitted score already exists in one place.

## T189
BLOCKER: needed only under ledger shape B; the working choice is shape A.
OPTIONS a) WAITING on the contract release settling the shape. b) CLOSE now (shape A, L3233). c) DO NOW: grep list of path files (busywork, no goal movement).
PICK: a, block "WAITING on T201 release: shape B only; close then if A stands".
DATA: `sed -n 3233p .ledger/ledger.jsonl` (A, PROVISIONAL, release is the owner's); data-pack T189 "only needed under shape B". UNDO: unblock. WRONG IF: owner picks B, then it goes first.

## T190
BLOCKER: same as T189, shape B only, plus a kit-code write.
OPTIONS a) WAITING with T189. b) CLOSE. c) DO NOW: build the guard on a copy (work for a shape not chosen).
PICK: a, same block text as T189.
DATA: L3233; `grep -n 'id: T19[01]' integration-2026-12-05/queue.yaml` (T191 lists T190 as dependency; its criterion 3 asks 2 of 2 shapes, so dropping now could strand that bar). UNDO: unblock. WRONG IF: T191 is shown meetable without T190 and shape A is confirmed by the owner; then CLOSE.

## T191
BLOCKER: there is no final v2.0 draft to rehearse until T182 (north-star words) and T187 (carry list) are done.
OPTIONS a) DO NOW: third rehearsal (L3233 says no more rehearsals). b) WAITING on T182 then T187. c) CLOSE (loses the rollback proof T201 requires).
PICK: b, block "WAITING on T182 and T187: final draft does not exist".
DATA: L3173 (dry run 2: 19 passed, not final); queue.yaml line 68 depends on T188, dropped at L3294: fix that dependency in the queue or it never releases. UNDO: unblock. WRONG IF: the draft is already final.

## T195
BLOCKER: it edits slow_consolidate.py, a live pipeline writer that D58 keeps behind its own yes; also language is "unknown" on all rows.
OPTIONS a) DO NOW: on copies, find a real language source and make the guard refuse placeholders. b) WAITING until the owner raises it. c) OWNER: yes to the writer change and log path; blast: slow_consolidate.py and sealed window outputs; revert plus restore from copy.
PICK: c, ask once now, plainly, because stored repeat knowledge is the knowledge goal itself; the ask states that the 8/8 match was circular and language is unfilled, with bars unchanged.
DATA: L3191, L3193, L3092 (`sed -n '3092p;3191p;3193p'`); GO.md goal 11-26 "repeated knowledge is stored and not re-shown". UNDO: git revert, remove log by literal path. WRONG IF: a later owner line already lifts this, or the writer is not live code.

## T196
BLOCKER: T195 not done; it also edits developments_v0.py and ladder_v0.py.
OPTIONS a) WAITING on T195. b) DO NOW: known-stories half on nested e2e-3/e2e-4 on copies (47 stories, tiny, closes nothing). c) OWNER: bundle its code yes into the T195 ask.
PICK: a, block "WAITING on T195 (I7)"; mention in the T195 ask that this is what makes the reader see only what is new.
DATA: L3192 (known-stories half not testable on 101/102), L3201. UNDO: unblock. WRONG IF: I8 can be run correctly without the stored log.

## T197
BLOCKER: live_trace refactor needs its own live-code yes; it moves neither the CPU reader nor the knowledge view.
OPTIONS a) WAITING until a change actually needs the config. b) CLOSE (env flags keep working; refile later). c) OWNER: ask for the refactor.
PICK: a, block "WAITING: not asked of the owner until after I7/I8; no goal movement"; do not add it to the ask.
DATA: plan text in data-pack ("env flags still work"); `grep -o 'os.environ[^)]*)' projects/world-state/live_trace.py projects/world-state/live_trace_v4.py | wc -l` gives 22. UNDO: unblock. WRONG IF: flag drift is shown to have spoiled a scored run.

## T201
BLOCKER: contract release is the owner's, and T182, T187, T191 are not done; decision 3 is also unanswered.
OPTIONS a) WAITING on those three. b) OWNER now (premature: nothing final to release). c) CLOSE (loses the migration the owner asked for).
PICK: a, block "WAITING on T182, T187, T191; then your release".
DATA: data-pack T201 needs line; L3233; L3241 (release stays with owner). UNDO: unblock. WRONG IF: the owner releases earlier by name.

## T202
BLOCKER: nothing to verify before T201.
OPTIONS a) WAITING on T201. b) DO NOW: pre-write the check script (busywork until the draft is final). c) CLOSE (loses the verification).
PICK: a, block "WAITING on T201; poller resume needs your yes".
DATA: queue.yaml line 91 (depends_on T201, gate:restart). UNDO: unblock. WRONG IF: T201 is dropped; then close with it.

## Order
Block the WAITING ones now (clears false Ready) -> T181 scoring -> send T195 ask with T182 words and the Q2/truth question -> T195 -> T196 -> T182 answer: T187 -> T191 -> T201 -> T202 (T189/T190 close at T201 if A stands); T152 on Q2; T197 last.
No bar lowered. No MM3 run by this voter.
