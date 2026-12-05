# Voter C [S2]. Lens: risk and reuse

## BLOCKER
S-0003 requires "2 independent humans + a third adjudicates" and "alpha >= 0.667 per key used"; the owner's rule is no human raters ever.
No on-disk public set labels any of the 16 keys exactly (exact 0, proxy 6, none 10; blind reader accepts only 3 proxies), so there is no approved substitute (C-0011, N-0056).

## OPTIONS
### a. Record step 3 as NOT MET; keep the bar; later work is agreement-only; keep looking for open truth
- Measured: nothing new as truth. Existing proxy AP stays labelled "proxy" (S04p: 4 keys scored; MN-DS and SENTiVENT).
- Truth: none for the 16 keys. Per-key status for all 16: exact / proxy / none.
- S-0003 bar: CANNOT be met. Quoted unchanged; S-0003 stays open.
- Closable: none of 4, 5, 9, 10, 11. Their runs may continue only as "agreement with Clef, closes nothing".
- Open-truth intake, rule written before any search: free and open licence incl. text terms; human labels; published alpha >= 0.667; label wording and direction match the key; no student score looked at before accepting.
- Cost: none (CPU, reading). Blast radius: ledger notes only; undone by a superseding note.
### b. Model jury in place of raters (local open-weight models from different families, or Claude jurors)
- Measured: alpha among models; Clef and student against the jury vote. Keys: up to 16.
- Truth: none. This is system agreement, which the owner says is not accuracy. Method row 2: paraphrases of one model are not independent; shared errors between vendors are unmeasured here.
- S-0003 bar: CANNOT be met. A model alpha >= 0.667 is a different quantity under the same name. This is the most likely way the bar gets lowered without anyone saying so.
- Closable: none honestly. Cost: local GPU (owner yes) or hosted money (owner yes); hosted Jev may not see article text; Claude jurors send article text off the machine and spend weekly tokens; each model needs a licence check.
- Blast radius: high. The labels would be reused downstream as "reference".
### c. Written exception: narrow step 3 to keys with public human-labelled proxies and score against those
- Measured: Clef and student TPR/FPR with Wilson intervals on MN-DS / SENTiVENT labels. Keys: at most 6; 3 accepted by both readers (health_risk up and down, job_security up).
- Truth: related, weaker labels. SENTiVENT's README reports alpha 0.809 on its own event subtypes; that is NOT alpha for our keys. MN-DS train.jsonl has no annotator field.
- S-0003 bar: CANNOT be met. Of those 3, the student has a head for 1 (health_risk up); health_risk down and job_security up have 4 and 2 Clef positives. No proxy gives direction on general household news.
- Closable: none. TPR/FPR on a topic label would feed step 5's ACC formula with the wrong quantity.
- Risks: choosing keys now is post-hoc (proxy scores already seen: 53x base vs 1.8x). MN-DS is scoring only; its training grant (L2751) covers one re-ranker; article-text terms unconfirmed. SENTiVENT is scoring only and company-finance news. Clef scoring needs the local GPU server.

## PICK: a
- It is the only option that neither moves the bar nor renames agreement as truth, and it reuses the truth map, S3M manifest, S04p scores and the CPU harnesses.
- It matches DECISION-LAYER Q3 (L3228, 3 of 3: keep method order, release no later step). It does not itself release steps 4-11. The conflict with the later agent reading of D61 (audit section 3.1) must be put to the owner, not settled by this vote.
- D60/D61 do not cover a substitute for raters: raters are a GATE in the decide skill and a stop in D-0006, and "lowering or moving a bar after results are seen" is a GATE.
- What the owner would have to allow: nothing to record a. One yes/no: "Step 3 cannot be met under the no-raters rule; its bar stays as written; may steps 4-11 run as agreement-only, closing nothing, until an open truth source passes the intake rule?" If no: those steps stop and work goes to the intake search only.
- Say plainly to the owner: under current rules and data, the method's target (CPU reader errors inside F-0020 tolerance, confirmed against truth) cannot be demonstrated. What can still be shown is output tolerance against Clef (as in S05off, which fails: 8.36), a substitute claim, not accuracy.
- Not recommended under a: more Clef labelling to fill the S-0003 sample (action 2 of the audit). It needs GPU yes and without a reference it adds volume around the blocker.
- Reuse hygiene, free: do not cite the 880 as frozen-clean (119 title overlaps, N-0063); 39 changed or missing evidence files need re-pinning (audit 3.7, not re-run by me).

## DATA (opened; run from /workspace)
- `cat "docs/research/2026-10-18 Fable method.md"`: rows 1-12 (grep), section 4, pitfalls.
- `node tools/ledger.mjs show S-0003` (also R-0233, R-0237); `show C-0011` (R-0238 to R-0244); `show N-0056`; `show D-0006`; `show D-0014`.
- `cat knowledge_pipeline/integration-2026-12-05/{fable-alignment.md,s3-manifest/notes.md,b3-truthmap/truth_map_v2.tsv,b3-truthmap/notes.md}`; `s04-proxy/proxy_scores.json` (first 4500 bytes).
- `grep` on `knowledge_pipeline/.ledger/ledger.jsonl`: D59, D60, D61, D65, D66, L3228, T158 MN-DS licence note.
- `cat .claude/skills/decide/SKILL.md`; `data/anchors/sentivent/{LICENCE.txt,LICENSE}` (head); `grep -niE 'agreement|alpha' data/anchors/sentivent/README.md` (line 387); `kit/live/loop_permissions.json` lines 40-75; memory files feedback_no_human_labels, feedback_open_source_intake.
- Not done: no web search, no model call, no MM3 run, no recount of proxy rows.

## WRONG IF
- A file or a licence-checked public set is shown that passes all five intake conditions for any of the 16 keys (then c, for that key, with the bar applied to it, beats a).
- The owner has already approved a non-human substitute for S-0003 raters in recorded words (check: `grep -i rater` in both ledgers for a D-line quoting the owner).
- After adopting a, any of steps 4, 5, 9, 10, 11 is closed, or an agreement or proxy number is reported as accuracy (check: `node tools/ledger.mjs board` and the review sheet).
