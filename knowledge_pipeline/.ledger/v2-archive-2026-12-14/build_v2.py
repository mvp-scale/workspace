#!/usr/bin/env python3
"""Inject v2/shared.js + v2/<page>.js into viewer.html between /*V2-START*/ and /*V2-END*/. Run by ONE session (the lead); page agents never run it."""
import re, pathlib, sys
d = pathlib.Path(__file__).parent; v = d.parent / 'viewer.html'
pages = ['story','engine','live','map','work','training','quality','rules']
body = (d/'shared.js').read_text() + '\n'
for p in pages:
    f = d/f'{p}.js'
    body += f'/* ---- v2 {p} ---- */\n' + (f.read_text() if f.exists() else f"V2.{p} = () => V2.page(V2.strip({{tone:'quiet', line:'{p} v2: not built yet', events:[], ts:null}}));") + '\n'
s = v.read_text()
new = '/*V2-START*/\n' + body + '/*V2-END*/'
if '/*V2-START*/' in s: s = re.sub(r'/\*V2-START\*/.*?/\*V2-END\*/', lambda m: new, s, flags=re.S)
else: s = s.replace('/*WNS-START*/', new + '\n/*WNS-START*/', 1)
v.write_text(s); print('injected', len(body), 'bytes')
