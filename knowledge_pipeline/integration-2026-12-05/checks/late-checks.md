# Late checks (CHK, blind checker, read-only)

Scope: recompute only. No ledger writes, no long jobs rerun. Scratch scripts in /tmp/claude-0/s/573986683334/scratchpad/h-chk/.
Python: /workspace/models/embed-zs/.venv/bin/python -I

1. q-s08c macro-7 AP (7 keys with >=20 Clef majority positives; job_security|down has 15 and is excluded). Source: oof_R/a/b.npz vs data/step2/labels.jsonl (880, field keys).
   - R 0.4908, a 0.5180, b 0.5078. All equal result.json to 4 dp, and per-key AP matches too. **MATCH**
   - Prediction (>=0.56) not met for any arm, consistent with result.json.

2. Title overlap, S08b extras (scripts/s08b_allreads.py: 1,736 Clef-read stories minus the 880, minus title/text duplicates of the 880 = 855 extras).
   - Matched by normalised (lower-case, whitespace-collapsed) title against data/clef-labels/test_in.jsonl (2,000 titles): **67 of 855**. test300_in.jsonl (300) adds 5 titles, all already inside the 67.
   - Other frozen files (test.jsonl, test_2step300*, test_fast300.jsonl, test_noraw_partial.jsonl) have no title field, so they were not checked by title.
   - The S08b script does not exclude frozen-test stories.
   - q-s08c result.json records S08b_extras_matching_a_frozen_set = 119. I could not reproduce 119 by title, description or id. **MISMATCH** against the recorded 119 (my count 67). The 119 has no derivation in the files I read.

3. q-s11p/compare.json. Macro-7 AP recomputed from per_key ap_8M / ap_32M: 8M 0.4126, 32M 0.4232 (match macro7_ap). **MATCH**
   - Holm over the 7 primary keys: 1 significant key, civil_liberties|down (adjusted p 0.0042, 32M better). Holm adjusted values agree with p_boot x rank adjustment.
   - Outside the 7: job_security|down is significant (8M better, Holm p 0.0024), recorded under all_8_keys.

4. s04-proxy/proxy_scores.json, key health_risk|up (MN-DS proxy, "diseases and conditions").
   - Labels available: data/anchors/mn_ds/train.jsonl (category_level_2). Row ids equal the MN-DS record ids in order.
   - Recomputed AP from proxy_scores_rows.jsonl: 0.4861 (json 0.4861). Positives 100, base rate 0.0092 (match). **MATCH**
   - Proxy only, not truth. The CI and licence fields were not checked.

5. s07-candidates/candidates.jsonl.
   - 1,228 rows over 7 keys: public_service_quality|up 260, pay_growth|down 248, inequality|down 192, health_risk|down 181, pay_growth|up 150, private_debt|up 99, job_security|up 98. Sum 1,228 matches summary.json rows.
   - 1,000 unique story ids (228 stories appear under more than one key). summary.json unique_candidate_ids 1000 matches.
   - Overlap with the 880 ids in data/step2/labels.jsonl: 0. **MATCH**
