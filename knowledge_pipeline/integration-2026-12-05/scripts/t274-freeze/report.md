# T274 freeze report (2026-12-12)
CPU only, no ledger write, no hosted call, ids and counts only.
Script: `freeze_t274.py`. Logic COPIED (not imported) from `../t152-clean-slice/clean_slice.py`, because that file prints and overwrites its `result.json` on import. Original untouched.
Run: `cd /workspace && CUDA_VISIBLE_DEVICES= /workspace/models/embed-zs/.venv/bin/python -I -B knowledge_pipeline/integration-2026-12-05/scripts/t274-freeze/freeze_t274.py`

## Results (READ from the run output)
- Clean remainder A: 3,741 rows = matches. These are 3,669 distinct data_id (72 rows share a data_id; train.jsonl has duplicate data_ids, clean_slice.py report counts rows). Slices are by distinct data_id.
- Split: sha256(data_id) mod 100: <30 DEV, 30-64 SEAL-A, 65-99 SEAL-B. No seed.

| Slice | File (chmod 444) | Lines | sha256 |
|---|---|---|---|
| DEV | /workspace/data/probe-runs-v2/t274-freeze/dev.ids | 1,084 | fc27ac060b44bf107d127496945b968df0207a41c74849db26272fbb3c9eae40 |
| SEAL-A | /workspace/data/probe-runs-v2/t274-freeze/seal-a.ids | 1,257 | 677b68470d2f5cca7fe81d036e6bfa2c2e6defce56a22deb2f183e93d23b2bee |
| SEAL-B | /workspace/data/probe-runs-v2/t274-freeze/seal-b.ids | 1,328 | 49914989a4f796a701e81fd8626563650c3b7d85c14f051fffe118c8b35b25c1 |

- Overlap with scored-run id sets (id files plus the seeded redraws in clean_slice.py): DEV 0, SEAL-A 0, SEAL-B 0. Files only: 0, 0, 0. Slice-vs-slice: 0.
- DEV: n 1,084; majority guess 0.1614 (society); two-guess chance 0.2906 (society + human interest).
- Topic counts per slice are in the script output (17 topics). DEV is thin for: economy 6, lifestyle 3, arts 3, weather 1.

## Against the L4276 prediction (READ L4276)
- 3,741 found: HIT.  Overlap 0: HIT.  Baseline 0.2906 in 0.25 to 0.35: HIT.
- DEV 1,084 vs predicted 1,100 to 1,150: MISS (low by 16; because of the 72 duplicate-data_id rows and hash variation).  SEAL-A 1,257 vs 1,300 to 1,330: MISS (low by 43).  SEAL-B 1,328: HIT.
- Percent split by distinct id: DEV 29.5, SEAL-A 34.3, SEAL-B 36.2: near 30/35/35.

## Notes
- Scored-run id files are the ones clean_slice.py reads (items_*, gold_*, split spec). Its seeded draws (seed 20261105/6/7) are not files; I recomputed them, so that part of the check is INFERRED reproduction as in T152.
- Rule: see `RULE.md`. L755 (read): human interest has no topic of ours by design, excluded and reported separately; this is not restated for D74, so flagged as INFERRED carry-over.
