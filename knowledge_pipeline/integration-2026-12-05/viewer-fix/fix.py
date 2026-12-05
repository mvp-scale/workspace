import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
sub("""  const s = shown(st, t);
  if (staleIds.includes(t.id)) return { tone: 'warn', label: 'Stalled', detail: `no update since ${t.lastTs.slice(0, 10)}` };""",
"""  const s = shown(st, t);
  // 2026-12-05 owner: 'needs you' holds only owner calls to action. A block is one only when its own text starts NEEDS YOU; other blocks are parked.
  if (s === 'blocked') return /^NEEDS YOU/i.test(t.blockedBy ?? '') ? { tone: 'stop', label: 'Needs you', detail: t.blockedBy } : { tone: 'quiet', label: 'Parked', detail: t.blockedBy ?? '' };
  if (staleIds.includes(t.id)) return { tone: 'live', label: 'Stalled', detail: `no update since ${t.lastTs.slice(0, 10)}` };""")
sub("""  if (s === 'blocked') return { tone: 'stop', label: 'Blocked', detail: t.blockedBy ?? '' };\n""","")
sub("needsYou: all.filter((t) => ['blocked'].includes(t.status)).length","needsYou: all.filter((t) => t.status === 'blocked' && t.tone === 'stop').length")
sub("      ...all.filter((t) => t.status === 'blocked').map((t) => ({ id: t.id, why: /^NEEDS YOU/.test(t.detail) ? t.detail : `Needs you: ${t.detail}` })),","      ...all.filter((t) => t.status === 'blocked' && t.tone === 'stop').map((t) => ({ id: t.id, why: t.detail })),")
sub("      ...staleIds.map((id) => ({ id, why: `Stalled: ${byId[id].detail}` })),\n","")
sub("[])(readyToEnforce(st)),","[])(readyToEnforce(st).filter((r) => st.modes[r.rule] !== 'warn')),   // a rule a decision line set to warn has been answered")
open(p,'w').write(s)
