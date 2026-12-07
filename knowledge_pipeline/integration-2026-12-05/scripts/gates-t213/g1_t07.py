#!/usr/bin/env python
"""T213 gate 1 (PROVISIONAL): case T07 of simulation/check-consolidate.py. Runs that check unchanged (it is read-only on the pipeline; writes only a temp folder) on the small trace given,
and counts its T07 lines. Prints counts and PASS/FAIL only.
Usage: CUDA_VISIBLE_DEVICES= python -I g1_t07.py [trace_dir]   (default runs-e2e-104/trace)"""
import subprocess, sys
tr = sys.argv[1] if len(sys.argv) > 1 else '/workspace/demo/mockups/structure-live/runs-e2e-104/trace'
r = subprocess.run(['/workspace/models/embed-zs/.venv/bin/python', '-I', '/workspace/knowledge_pipeline/simulation/check-consolidate.py', '--trace', tr], capture_output=True, text=True, timeout=540, env={'CUDA_VISIBLE_DEVICES': '', 'PATH': '/usr/bin:/bin'})
t07 = [l for l in r.stdout.splitlines() if l.split(' ', 2)[1:2] == ['T07:'] or l.startswith(('PASS T07', 'FAIL T07'))]
n = len(t07); p = sum(l.startswith('PASS') for l in t07)
for l in t07: print(l[:4], l.split(':')[0][5:], '|', l.split(' ', 2)[2].split(' (')[0][:0] or '', end=''); print()
print('exit_code', r.returncode, '(whole check; other cases not gated here)')
print('gate1 T07 n_in=%d n_pass=%d value=%d/%d %s | synthetic made-up inputs: THIN (1 syndication case + 2 controls)' % (n, p, p, n, 'PASS' if n == 3 and p == n else 'FAIL'))
