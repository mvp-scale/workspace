#!/usr/bin/env python3
"""Merge plan/crosswalk/cards/card-*.yaml with contract-v2.0-draft/components.yaml into component_cards.json (I1c).
card_state = is the card filled (filled | none = stub). component_status = components.yaml status (proved | weak | PROVISIONAL | none). They are different fields.
Run with python3 -I. Reads only, writes component_cards.json beside this file."""
import glob, json, os, yaml
H = os.path.dirname(os.path.abspath(__file__)); KP = '/workspace/knowledge_pipeline'; P = KP + '/integration-2026-12-03/plan'
cy = yaml.safe_load(open(P + '/contract-v2.0-draft/components.yaml'))
comps = {c['id']: dict(c, stage=s['name']) for s in cy['stages'] for c in s['components']}
cards = [(os.path.basename(f), yaml.safe_load(open(f))) for f in sorted(glob.glob(P + '/crosswalk/cards/card-*.yaml'))]
def resolve(x):
    t = str(x).split()[0].split(':')[0]
    if t.startswith('('): return {'path': x, 'found': None, 'why': 'not a file (declared not built)'}
    for base in (KP, '/workspace'):
        if glob.glob(os.path.join(base, t)): return {'path': x, 'found': os.path.relpath(os.path.join(base, t), '/workspace')}
    base = KP + '/projects/world-state'
    for cand, why in ((t, 'listed path is wrong: file sits under projects/world-state/'), (os.path.basename(t), 'listed folder is wrong'), (t.split('.')[0] + '.py', 'listed as module.function')):
        if os.path.isfile(os.path.join(base, cand)): return {'path': x, 'found': os.path.relpath(os.path.join(base, cand), '/workspace'), 'corrected': why}
    return {'path': x, 'found': None, 'why': 'no such file found'}
out = []
for cid, c in comps.items():
    mine = [{'file': f, 'card_id': k.get('id'), 'card_state': k.get('status'), 'serves': k.get('serves'), 'measure': k.get('measure'), 'baseline': k.get('baseline'), 'gate': k.get('gate'), 'known_negatives': k.get('known_negatives')} for f, k in cards if k.get('component') == cid]
    out.append({'component': cid, 'stage': c['stage'], 'component_status': c.get('status'), 'lifecycle_step_reached': c.get('lifecycle_step_reached'), 'truth_source': c.get('truth_source'),
                'ledger_evidence': c.get('evidence'), 'paths': [resolve(x) for x in c.get('implementation') or []], 'cards': mine})
json.dump({'meta': {'draft': True, 'note': 'component_status and lifecycle are agent readings in components.yaml, not confirmed by the owner'}, 'components': out}, open(H + '/component_cards.json', 'w'), indent=1, default=str)
filled = [m for o in out for m in o['cards'] if m['card_state'] == 'filled']
def ok(m):
    me = m['measure'] or {}
    return all(str(me.get(k, 'unknown')) not in ('unknown', '', 'None') for k in ('n', 'truth_source', 'score_file_or_line')) and m['known_negatives'] not in (None, 'unknown', [])
print('components %d, with a card %d' % (len(out), sum(bool(o['cards']) for o in out)))
print('filled cards %d, complete %d: %s' % (len(filled), sum(map(ok, filled)), [(m['card_id'], ok(m)) for m in filled]))
bad = [(o['component'], p['path']) for o in out for p in o['paths'] if not p['found'] and not p['path'].startswith('(')]
print('paths listed %d, unresolved %d' % (sum(len(o['paths']) for o in out), len(bad))); [print(' -', *b) for b in bad]
fixed = [(o['component'], p['path'], p['found']) for o in out for p in o['paths'] if p.get('corrected')]
print('corrected paths %d' % len(fixed)); [print(' -', *b) for b in fixed]
from collections import Counter
print('component_status', dict(Counter(o['component_status'] for o in out)))
