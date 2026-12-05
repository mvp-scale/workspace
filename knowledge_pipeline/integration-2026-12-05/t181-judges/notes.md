# T181 outside judges per head (read-only, 2026-12-05, [S2])
Rows 13: 7 trained heads (groups by function) and 6 fields without a head.
Trained heads: 4 have a judge on disk with a stated licence (condition dial, pulse kinds, story type, topic); 1 has a judge on disk with unknown licence (condition presence); 2 have none (biodiversity direction, traits).
None of the 4 is judged in full: dial = change direction only; pulse = 1 of 6 kinds; story type = proxy for 2 of 4, non-commercial licence; topic = licence from a web read, 2019 text.
Fields without a head: 4 have an on-disk reference (direction, country, focus, recent), 2 have none (scope, media). None is per-article gold except direction roles on finance text.
Command (from /workspace):
`python3 -c "import csv;r=list(csv.DictReader(open('knowledge_pipeline/integration-2026-12-05/t181-judges/judges.tsv'),delimiter='\t'));h=r[:7];print(len(r),sum(x['on_disk_path_or_-']!='-' and x['licence_or_unknown']!='unknown' and not x['head'].startswith('condition presence') for x in h),sum(x['licence_or_unknown']=='unknown' and x['on_disk_path_or_-']!='-' for x in h),sum(x['on_disk_path_or_-']=='-' for x in h))"`
Expected output: 13 4 1 2
Head list basis: model files in knowledge_pipeline/projects/world-state/runs/expert1/ and runs/pulse/traits_heads_v0.pkl; the head column of field_crosswalk_v1.csv names only t105-dial-head and v6b-story-type. Older versions are not listed.
Candidates-file correction: it says the full MN-DS set is not local; data/anchors/mn_ds/train.jsonl has 10917 rows.
ECB+ judges developments grouping, which is not a head, so it has no row.
Model-label agreement (Clef, Sonnet, Jev) is not counted as a judge.
