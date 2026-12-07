#!/usr/bin/env python
"""Q34 offset check (T205). Every span/statement in a saved trace window must resolve to
an item id and offsets whose source slice equals the quoted words.
Usage: CUDA_VISIBLE_DEVICES= python -I q34_offset_check.py <trace_dir> [--list-fails]
Prints COUNTS, ids, offsets and lengths only. Never prints article text or quotes.
Sources (all in stages_full of trace/a/<n>.json; item id = article_line.id, source = top-level text):
  facts.items [kind,s,e,text]       quoted words = text
  place_linker.items [span,text]    quoted words = text
  structure_pack.placed_spans       quoted words = word
  ner_fewnerd.mentions [label,s,e]  NO quoted words in record: offset bounds only, counted as unverifiable
Strict equality (no case folding); casefold-equal is reported beside it as diagnosis only."""
import json, glob, os, sys, collections

def spans(a):
    sf = a['stages_full']
    for i, x in enumerate(sf['facts']['items']):
        yield 'facts.' + x['kind'], i, x['s'], x['e'], x['text']
    for i, x in enumerate(sf['place_linker']['items']):
        yield 'place_linker', i, x['span'][0], x['span'][1], x['text']
    for i, x in enumerate(sf['structure_pack']['placed_spans']):
        yield 'structure_pack.' + x['hop'], i, x['start'], x['end'], x['word']
    for i, x in enumerate(sf['ner_fewnerd']['mentions']):
        yield 'ner_fewnerd', i, x[1], x[2], None

def main():
    d = sys.argv[1]; lf = '--list-fails' in sys.argv
    files = sorted(glob.glob(os.path.join(d, 'a', '*.json')), key=lambda p: int(os.path.basename(p)[:-5]))
    tot = collections.Counter(); per = collections.defaultdict(collections.Counter); fails = []
    for f in files:
        a = json.load(open(f)); t = a['text']; iid = a['article_line'].get('id')
        for src, i, s, e, q in spans(a):
            c = per[src]; c['n'] += 1
            if not iid or not isinstance(s, int) or not isinstance(e, int) or not (0 <= s < e <= len(t)):
                c['unresolved'] += 1; fails.append((os.path.basename(f), src, i, s, e, 'unresolved')); continue
            c['resolved'] += 1
            if q is None:
                c['no_quote'] += 1; continue
            c['quoted'] += 1
            if t[s:e] == q: c['pass'] += 1
            else:
                c['fail'] += 1; c['fail_casefold_eq'] += t[s:e].casefold() == q.casefold()
                fails.append((os.path.basename(f), src, i, s, e, 'len_slice=%d len_quote=%d' % (e - s, len(q))))
    print('window', d, 'items', len(files))
    print('%-22s %6s %8s %6s %6s %5s %9s %9s' % ('source', 'n', 'resolved', 'quoted', 'pass', 'fail', 'cf_eq', 'no_quote'))
    for src in sorted(per):
        c = per[src]; print('%-22s %6d %8d %6d %6d %5d %9d %9d' % (src, c['n'], c['resolved'], c['quoted'], c['pass'], c['fail'], c['fail_casefold_eq'], c['no_quote']))
        for k, v in c.items(): tot[k] += v
    n, q, p = tot['n'], tot['quoted'], tot['pass']
    print('ALL statements n=%d resolved=%d unresolved=%d quoted=%d pass=%d fail=%d no_quote=%d' % (n, tot['resolved'], tot['unresolved'], q, p, tot['fail'], tot['no_quote']))
    v1 = 100.0 * p / q if q else 0; v2 = 100.0 * p / n if n else 0
    print('Q34 value (denominator = spans with quoted words): %.2f%%  %s' % (v1, 'PASS' if p == q and tot['unresolved'] == 0 else 'FAIL'))
    print('Q34 value (denominator = all statements, no-quote counted as miss): %.2f%%  %s' % (v2, 'PASS' if p == n else 'FAIL'))
    if lf:
        for r in fails: print('FAIL', *r)
    sys.exit(0 if p == n else 1)
main()
