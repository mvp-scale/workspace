#!/usr/bin/env python
"""Q45 entry check (T205). Every item in the trace enters Extract with a Read record id and text hash.
Usage: CUDA_VISIBLE_DEVICES= python -I q45_entry_check.py <trace_dir>
Per item (trace/a/<n>.json): read id = article_line.id (non-empty); hash = article_line.input.text_sha1 (40 hex);
stricter: sha1(text) recomputed equals the recorded hash, and chars == len(text); also item present in chain.jsonl by seq.
Prints counts and item ids only."""
import json, glob, os, sys, hashlib, re
d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d, 'a', '*.json')), key=lambda p: int(os.path.basename(p)[:-5]))
chain = [json.loads(l) for l in open(os.path.join(d, 'chain.jsonl'))]
chain_seq = {c['seq'] for c in chain}
n = has_id = has_hash = rec = chars = inchain = full = 0; bad = []
for f in files:
    a = json.load(open(f)); al = a['article_line']; n += 1
    h = (al.get('input') or {}).get('text_sha1'); iid = al.get('id')
    ok_id = isinstance(iid, str) and len(iid) > 0
    ok_h = isinstance(h, str) and re.fullmatch(r'[0-9a-f]{40}', h) is not None
    ok_r = ok_h and hashlib.sha1(a['text'].encode()).hexdigest() == h
    ok_c = al['input'].get('chars') == len(a['text'])
    ok_ch = (al.get('seq') - 1) in chain_seq or al.get('seq') in chain_seq
    has_id += ok_id; has_hash += ok_h; rec += ok_r; chars += ok_c; inchain += ok_ch
    if ok_id and ok_h and ok_r:
        full += 1
    else: bad.append(os.path.basename(f))
print('window', d)
print('n_in=%d has_read_id=%d has_hash=%d hash_recomputes=%d chars_match=%d in_chain=%d' % (n, has_id, has_hash, rec, chars, inchain))
print('chain lines=%d' % len(chain))
print('Q45 n_pass=%d/%d value=%.2f%% %s' % (full, n, 100.0 * full / n if n else 0, 'PASS' if full == n and n > 0 else 'FAIL'))
for b in bad: print('FAIL item file', b)
sys.exit(0 if full == n and n else 1)
