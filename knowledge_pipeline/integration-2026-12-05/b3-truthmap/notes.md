# B3 truth map v2 (read-only, 2026-12-05, [S2])
Counts: exact 0, proxy 6, none 10 (4 of the 10 are unsettled splits: civil_liberties|down, pay_growth up and down, trust_institutions|down).
Rule applied: proxy = a label in a file on disk names the event or topic in the key's question wording. A split stays shown as none.
Proxy means related and weaker. No proxy here is accepted as truth, and none labels the key on ordinary-household general news with its direction.

## Commands (run from /workspace)
- Fit counts: `python3 -c "import csv,collections as c;r=list(csv.DictReader(open('knowledge_pipeline/integration-2026-12-05/b3-truthmap/truth_map_v2.tsv'),delimiter='\t'));print(c.Counter(x['fit'] for x in r),sum(x['split_note'].startswith('SPLIT') for x in r))"`
- SENTiVENT event counts, MN-DS category counts, 16 keys: `kev/.venv/bin/python -I knowledge_pipeline/integration-2026-12-03/lanes/eng/truth_counts.py`
- MN-DS titles per category: `kev/.venv/bin/python -c "import json;[print(r['title']) for r in map(json.loads,open('data/anchors/mn_ds/train.jsonl')) if r['category_level_2']=='fundamental rights']"`
- SENTiVENT licence scope: `grep -A5 'Third-Party Source Material' data/anchors/sentivent/LICENSE`
- civil_comments licence: `grep -rn cc0 data/sources/hf-cache/hub/datasets--google--civil_comments/snapshots/*/README.md`
- Crosswalk SENTiVENT meaning: `grep -n 'outside-gold:SENTiVENT' knowledge_pipeline/projects/world-state/specs/gen_crosswalk.py`
- Question wordings: `grep -E '^(prices|pay_growth|job_security),' probes/persona/rules_v2/dial_attributes_extra.csv probes/persona/rules_v2/dial_attributes.csv`

## Corrections to the earlier readings
- SENTiVENT CC BY 4.0 covers annotations and dataset material; the LICENSE excludes the source news articles.
- The recon's "nothing else maps to any of the 16 keys" missed MN-DS categories and SENTiVENT Employment subtypes.
- MN-DS has no licence file in data/anchors/mn_ds; its CC BY 4.0 rests on a recorded web read.

## Limits
- MN-DS titles and SENTiVENT mentions were sampled (about 12 per MN-DS category, a subset of mentions), not read in full.
- Category label origin (dataset authors, not a model) rests on the project record; train.jsonl has no annotator field.
- Off-disk sources in truth_map.tsv (CIRAD animal disease set, OSF scandal cases) were not re-checked and are not counted.
