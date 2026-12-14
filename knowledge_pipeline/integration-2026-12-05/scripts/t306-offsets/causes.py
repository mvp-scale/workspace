"""T306: sort the structure_pack.placed_spans quotes that do not match their slice, by cause. Counts only; never prints article text.
Usage: CUDA_VISIBLE_DEVICES= python3 -I causes.py <trace_dir>
Causes, first match wins: same_after_casefold, same_after_whitespace_squeeze, shifted_near (word found within 40 chars of the stored start; shift size counted), found_elsewhere (word appears in the text, further away), not_in_text (word never appears as written: the word is a changed form), bad_range."""
import json, glob, os, re, sys, collections
d = sys.argv[1]; C = collections.Counter(); shifts = collections.Counter(); by_hop = collections.defaultdict(collections.Counter); n = 0; m = 0
for f in sorted(glob.glob(os.path.join(d, 'a', '*.json'))):
    a = json.load(open(f)); t = a['text']
    for x in a['stages_full']['structure_pack']['placed_spans']:
        n += 1; s, e, w = x['start'], x['end'], x['word']
        if not (isinstance(s, int) and isinstance(e, int) and 0 <= s < e <= len(t)): C['bad_range'] += 1; by_hop[x['hop']]['bad_range'] += 1; m += 1; continue
        if t[s:e] == w: continue
        m += 1; sl = t[s:e]
        if sl.casefold() == w.casefold(): c = 'same_after_casefold'
        elif re.sub(r'\s+', ' ', sl).strip() == re.sub(r'\s+', ' ', w).strip(): c = 'same_after_whitespace_squeeze'
        else:
            near = t.find(w, max(0, s - 40)); 
            if near != -1 and near <= s + 40: c = 'shifted_near'; shifts[near - s] += 1
            elif w in t: c = 'found_elsewhere'
            elif w.casefold() in t.casefold(): c = 'found_elsewhere_casefold'
            else: c = 'not_in_text'
        C[c] += 1; by_hop[x['hop']][c] += 1
print('placed_spans n=%d misaligned=%d (%.2f%%)' % (n, m, 100 * m / n if n else 0))
for k, v in C.most_common(): print('  %-30s %5d  %5.1f%% of misses' % (k, v, 100 * v / m if m else 0))
print('  shift sizes (chars, near cases), top 8:', shifts.most_common(8))
for h, c in by_hop.items(): print('  hop', h, dict(c))
