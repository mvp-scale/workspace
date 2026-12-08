#!/usr/bin/env python3
"""Gap check: does every user-visible string in the OLD viewer tab code appear on the new page (or its linked old-record page)?
Source of the old inventory = string literals in the old viewer.html functions (independent of the written brief).
Writes gap-check-report.md and gap-check.json next to this file. Exit 0 always; read the report."""
import re, json, html, sys, os
V = '/workspace/knowledge_pipeline/.ledger/viewer.html'
HERE = os.path.dirname(os.path.abspath(__file__)); V3 = HERE + '/../v3'
src = open(V).read()
def fn_body(name):
    m = re.search(r'\bfunction\s+' + re.escape(name) + r'\s*\(', src) or re.search(r'\bconst\s+' + re.escape(name) + r'\s*=\s*(?:\([^)]*\)|\w+)\s*=>', src)
    if not m: return None
    i = src.index('{', m.end()); d = 0; j = i
    while j < len(src):
        c = src[j]
        if c == '{': d += 1
        elif c == '}':
            d -= 1
            if d == 0: break
        j += 1
    return src[i:j+1]
# old tab -> (old functions, new pages that must carry its text)
TABS = {
 'engine':   (['engineView'], ['v4/engine.html', 'v3/engine-elements.html']),
 'live':     (['liveView', 'runRow', 'runningStrip', 'truthStrip'], ['v3/live.html', 'v3/live-elements.html']),
 'map':      (['mapView', 'capSheet', 'stageSheet'], ['v4/map.html']),
 'work':     (['work', 'taskSheet', 'phaseSheet'], ['v4/work.html']),
 'training': (['trainingView0'], ['v4/training.html']),
 'quality':  (['quality', 'gateSheet'], ['v4/quality.html']),
 'rules':    (['rules', 'ruleSheet', 'starSheet'], ['v4/rules.html']),
 'world news': (['opsView'], ['v3/world-news.html', 'v3/world-news-elements.html']),
}
def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', html.unescape(s).lower())).strip()
def literals(body):
    out = []
    for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`", body, re.S):
        s = m.group(1) or m.group(2) or m.group(3) or ''
        s = re.sub(r'\$\{[^}]*\}', ' ', s).replace('\\n', ' ').replace("\\'", "'")
        s = re.sub(r'<[^>]+>', ' ', s)
        n = norm(s)
        words = n.split()
        if len(words) < 2 or len(n) < 8 or len(n) > 200: continue
        if re.search(r'[{};=]|^(http|\.|#)|=>|function|var\(--', s): continue
        if sum(c.isalpha() for c in s) < 0.6 * len(s): continue
        out.append((s.strip(), n))
    seen = set(); res = []
    for s, n in out:
        if n not in seen: seen.add(n); res.append((s, n))
    return res
def page_text(rel):
    p = os.path.normpath(os.path.join(HERE, '..', rel))
    return norm(re.sub(r'<style.*?</style>|<script.*?</script>', ' ', open(p).read(), flags=re.S | re.I).replace('<', ' <')) if os.path.exists(p) else None
rep = {}; lines = ['# Gap check report', '', 'Old inventory = user-visible string literals in the OLD viewer.html tab functions (script reads the code). New text = the v4/v3 mock pages. FOUND = the normalised string is on a new page; CLOSE = at least 80 percent of its words are present on a new page; MISSING = neither.', '']
tot = dict(found=0, close=0, missing=0, n=0)
for tab, (fns, pages) in TABS.items():
    texts = {p: page_text(p) for p in pages}
    absent = [p for p, t in texts.items() if t is None]
    allt = ' '.join(t for t in texts.values() if t)
    wset = set(allt.split())
    lit = []
    for f in fns:
        b = fn_body(f)
        if b is None: lines.append(f'- function {f} NOT FOUND in viewer.html'); continue
        lit += literals(b)
    seen = set(); lit = [(s, n) for s, n in lit if not (n in seen or seen.add(n))]
    found = []; close = []; miss = []
    for s, n in lit:
        if not allt: miss.append(s); continue
        if n in allt: found.append(s)
        else:
            w = n.split(); cov = sum(x in wset for x in w) / len(w)
            (close if cov >= 0.8 else miss).append(s)
    rep[tab] = dict(n=len(lit), found=len(found), close=len(close), missing=miss, close_list=close, pages=pages, absent_pages=absent)
    for k, v in (('n', len(lit)), ('found', len(found)), ('close', len(close)), ('missing', len(miss))): tot[k] += v
    lines += [f'## {tab}: {len(lit)} old strings; FOUND {len(found)}, CLOSE {len(close)}, MISSING {len(miss)}', f'New pages: {", ".join(pages)}' + (f' (NOT YET BUILT: {", ".join(absent)})' if absent else ''), '']
    if miss:
        lines.append('MISSING (each needs a verdict: moved with a named place, retired with evidence, or restored):')
        lines += [f'- {s[:160]}' for s in miss]; lines.append('')
lines.insert(2, f'TOTAL: {tot["n"]} old strings; FOUND {tot["found"]}, CLOSE {tot["close"]}, MISSING {tot["missing"]}.')
lines.insert(3, '')
open(HERE + '/gap-check-report.md', 'w').write('\n'.join(lines)); json.dump(rep, open(HERE + '/gap-check.json', 'w'), indent=1)
print(lines[2]); [print(f'{t:11} n={r["n"]:3} found={r["found"]:3} close={r["close"]:3} missing={len(r["missing"]):3} absent={r["absent_pages"]}') for t, r in rep.items()]
