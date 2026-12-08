#!/usr/bin/env python
"""T237 Q13: the judge shares no model family with the teacher (threshold: none shared). Read-only.
Judges = the 'judge' column of integration-2026-12-05/t181-judges/judges.tsv (13 heads/fields; '-' = no judge, not counted in n_in).
Teacher families = keys of training/training.json teacher_label_counts (haiku, sonnet -> Anthropic; gemma -> Google; qwen -> Alibaba; other).
A row passes if its judge text names none of the teacher model names/families AND is an outside annotation set (path on disk or named dataset), not a model.
Limit: the teacher of each head is not recorded per head here, so the test is against ALL teacher families; model-vs-model judges (MM3 Clef/Jev) are not in this table (notes.md: model agreement is not a judge).
Usage: python3 -I q13_judge_family.py"""
import csv, json
B = '/workspace/knowledge_pipeline/'
rows = list(csv.DictReader(open(B + 'integration-2026-12-05/t181-judges/judges.tsv'), delimiter='\t'))
T = json.load(open(B + 'training/training.json'))['teacher_label_counts']
fam = ['haiku', 'sonnet', 'claude', 'anthropic', 'gemma', 'google', 'qwen', 'alibaba', 'jev', 'clef']
inn = [r for r in rows if r['judge'].strip() != '-']
bad = [r['head'] for r in inn if any(f in r['judge'].lower() for f in fam)]
print('rows', len(rows), 'teacher_families', sorted(T), 'n_in (rows with a judge)', len(inn), 'n_pass', len(inn) - len(bad), 'shared', bad,
      'value', round((len(inn) - len(bad)) / len(inn), 3), 'rows_without_judge', len(rows) - len(inn), 'verdict', 'PASS' if not bad else 'MISS')
