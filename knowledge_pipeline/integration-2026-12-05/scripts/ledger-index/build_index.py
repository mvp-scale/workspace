#!/usr/bin/env python3
"""Build a DERIVED ledger index from a COPY of ledger.jsonl (read-only; stdlib only).
Usage: build_index.py [copy_in] [index_out]
Typed record kind `rec`:
 - non-note lines: own kind (task -> task_def; all others unchanged, incl. warning)
 - note lines: FIRST matching rule below, tested on the note text; no match -> 'untyped'.
"""
import json, re, sys, hashlib

IN = sys.argv[1] if len(sys.argv) > 1 else '/workspace/_remove/ledger-index/ledger-copy.jsonl'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/workspace/_remove/ledger-index/ledger-index.jsonl'

I = re.I
P = r'^(?:\[[^\]]*\]\s*)?\W*'   # optional leading tag like [S2] / [S?], then punctuation
# (rec, compiled regex) in priority order; matched against note text
NOTE_RULES = [
    ('decision_layer', re.compile(P + r'DECISION-LAYER', I)),
    ('owner_words',    re.compile(P + r'OWNER\b|OWNER \(verbatim', 0)),          # upper case OWNER at start, or "OWNER (verbatim" in text
    ('correction',     re.compile(P + r'CORRECTION\b', I)),
    ('pass_line',      re.compile(P + r'PASS LINE\b', I)),
    ('prediction',     re.compile(P + r'(PREDICT|PRE-REGISTER|PRE-REGISTRATION|PREREGISTER)', I)),
    ('score',          re.compile(P + r'SCORE', I)),                              # SCORE, SCORED, Score for
    ('receipt',        re.compile(P + r'RECEIPTS?\b|^.{0,120}\bRECEIPTS:', I)),
    ('verdict',        re.compile(P + r'VERDICT\b', I)),
    ('exception',      re.compile(P + r'EXCEPTION\b', I)),
    ('decision',       re.compile(P + r'DECISION\b', I)),
    ('measure',        re.compile(P + r'(RESULT|MEASURE)', I)),
    ('measure',        re.compile(P + r'(T\d+|P\d+)? ?measured\b', I)),
    ('verdict',        re.compile(r'^.{0,40}\bVERDICT\b', I)),
    ('note_other',     re.compile(P + r'T\d+ engine card:', I)),   # engine-card status notes, explicitly not typed further
    ('step',           re.compile(P + r'STEP\b', I)),
]
KIND_MAP = {'task': 'task_def'}

def rec_for(o):
    k = o.get('kind')
    if k != 'note':
        return KIND_MAP.get(k, k)
    t = o.get('text') or ''
    for name, rx in NOTE_RULES:
        if rx.search(t):
            return name
    return 'untyped'

def main():
    prev = None
    n = 0
    with open(IN, 'rb') as f, open(OUT, 'w', encoding='utf-8') as g:
        for n, raw in enumerate(f, 1):
            line = raw.rstrip(b'\n')
            o = json.loads(line.decode('utf-8'))
            row = {'n': n, 'id': o.get('id'), 'kind': o.get('kind'), 'task': o.get('task'),
                   'who': o.get('who'), 'rec': rec_for(o),
                   'prev': o.get('prev'), 'prev_computed': prev,
                   'sha': hashlib.sha256(line).hexdigest()}
            g.write(json.dumps(row, ensure_ascii=False) + '\n')
            prev = row['sha']
    print('rows', n)

if __name__ == '__main__':
    if '-h' in sys.argv: print(__doc__)
    for name, rx in NOTE_RULES: print('RULE', name, rx.pattern, file=sys.stderr)
    main()
