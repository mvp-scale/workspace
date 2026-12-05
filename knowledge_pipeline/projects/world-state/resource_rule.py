#!/usr/bin/env python3
"""I10c / T200 steps 2-3: the earn-a-row rule as data and the per-resource status table. Reads only; writes two spec files. python3 -I resource_rule.py"""
import csv, json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); R = '/workspace/probes/persona/rules_v2'
RULE = {'version': 'resource-earn-a-row-v1', 'status': 'draft; the owner may change the rule', 'source': 'fable-migration-plan.md M10; ledger L2885 baseline',
 'conditions': [
  {'id': 'series', 'text': 'a named outside series with an open licence, on disk or fetched under a per-date grant'},
  {'id': 'words', 'text': 'the resource words held as data with provenance'},
  {'id': 'half_life', 'text': 'a half-life backtested against that series on a held-out half of days'},
  {'id': 'units', 'text': 'at least 5 checkable units', 'min': 5}],
 'measured_only_if': 'all four', 'otherwise': 'PROVISIONAL (guess)',
 'registry': {'series': {}, 'words': {}, 'half_life': {}}, 'registry_note': 'empty: nothing has been registered; an entry needs a file path and its licence or provenance',
 'baseline': {'line': 'L2885', 'text': 'event-peak check 25 of 122 = 20.5 pct against chance 20.6 pct'}}
res = list(csv.DictReader(open(R + '/resources.csv'))); dials = list(csv.DictReader(open(R + '/dials.csv')))
ev = json.load(open('/workspace/data/anchors/truth/resource-truth-v7.json'))['event_peak']
n = collections.Counter(u['resource'] for u in ev['units'] if u['checkable']); h = collections.Counter(u['resource'] for u in ev['units'] if u['checkable'] and u['hit'])
rows = []
for r in res:
    i = r['id']; met = {k: i in RULE['registry'][k] for k in RULE['registry']}; met['units'] = n[i] >= 5
    rows.append({'resource': i, 'series_named_as_text': sorted({d['grounding_series'] for d in dials if d['resource_id'] == i and d['grounding_series']}), 'checkable_units': n[i], 'hits': h[i], **{'meets_' + k: v for k, v in met.items()}, 'met': sum(met.values()), 'status': 'measured' if all(met.values()) else 'PROVISIONAL (guess)'})
json.dump(RULE, open(H + '/specs/resource_rule_v1.json', 'w'), indent=1); json.dump({'rule': RULE['version'], 'rows': rows}, open(H + '/specs/resource_status_v1.json', 'w'), indent=1)
print('resources', len(rows), 'with >=5 units', sum(x['meets_units'] for x in rows), 'meeting 4 of 4', sum(x['met'] == 4 for x in rows), 'units', sum(x['checkable_units'] for x in rows), 'hits', sum(x['hits'] for x in rows), 'with a series named as text', sum(bool(x['series_named_as_text']) for x in rows))
for x in rows: print('%-22s units %2d hits %2d met %d/4 %s' % (x['resource'], x['checkable_units'], x['hits'], x['met'], x['status']))
