#!/usr/bin/env python
"""T213 gate 3: conflicting statements keep both sides with their sources, one window. Counts only, no text.
Window: runs-e2e-102/trace/slow_consolidate (knowledge.json contested list + consolidated.json edges, written by the pipeline's own run).
Denominator = conflicts in the window = contested_kept + contested_dropped (knowledge.json join), reported; the pass test is over the kept conflicts plus an account of each dropped one.
Per kept conflict PASS: two distinct sides (edge ids); each side's edge exists in consolidated.json with >=1 fragment carrying an article id and a publisher; each side has a day and a quote field present (not printed).
Second view: assertion edges whose own fragments carry both polarities (positive and negative) in one edge: all fragments kept (fragments_n == len(fragments)). Counts only.
Usage: CUDA_VISIBLE_DEVICES= python -I g3_conflicts.py [slow_consolidate_dir]"""
import json, sys, os, collections
d = sys.argv[1] if len(sys.argv) > 1 else '/workspace/demo/mockups/structure-live/runs-e2e-102/trace/slow_consolidate'
K = json.load(open(os.path.join(d, 'knowledge.json'))); C = json.load(open(os.path.join(d, 'consolidated.json'))); edges = {e['id']: e for e in C['edges']}
J = K['join']; kept = J.get('contested_kept'); dropped = J.get('contested_dropped') or {}; nd = sum(dropped.values()); lst = K['contested']
print('conflicts in window: kept=%s (list len %d), dropped=%d %s; counters.contested n=%s (edges, = 2 per conflict)' % (kept, len(lst), nd, dict(dropped), K['counters']['contested']['n']))
ok = 0
for i, c in enumerate(lst):
    sides = c['sides']; good = len(sides) == 2 and len(set(sides)) == 2
    for sid, s in sides.items():
        e = edges.get(s.get('edge')); fr = (e or {}).get('fragments') or []
        good &= bool(e) and any(f.get('art') and f.get('pub') for f in fr) and bool(s.get('day')) and 'quote' in s and bool(str(s.get('quote') or '').strip())
        print('conflict c%02d side %s edge_found=%s fragments=%d with_source=%d has_day=%s has_quote=%s' % (i, sid, bool(e), len(fr), sum(1 for f in fr if f.get('art') and f.get('pub')), bool(s.get('day')), bool(str(s.get('quote') or '').strip())))
    ok += good
den = len(lst) + nd
print('gate3a kept conflicts n_in=%d n_pass=%d value=%.1f%% %s | window denominator (kept+dropped)=%d, dropped by rule=%d (%s): a dropped self_pair has one edge on both sides, so it is not a two-sided conflict (counted as not-a-conflict, not as a lost side)' % (len(lst), ok, 100.0 * ok / max(1, len(lst)), 'PASS' if lst and ok == len(lst) else 'FAIL', den, nd, dict(dropped)))
mixed = 0; keep = 0
for e in edges.values():
    if e['kind'] != 'assertion': continue
    pol = {f.get('polarity') for f in e['fragments']} & {'positive', 'negative'}
    if len(pol) == 2: mixed += 1; keep += e['fragments_n'] == len(e['fragments'])
print('gate3b edges with both polarities in their fragments n_in=%d n_pass=%d %s (info: sides inside one edge are kept as fragments)' % (mixed, keep, 'PASS' if keep == mixed else 'FAIL'))
print('THIN: %d kept conflict(s) in the window' % len(lst))
