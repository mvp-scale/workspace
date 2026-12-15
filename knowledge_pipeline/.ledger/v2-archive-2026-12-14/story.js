/* v2 Story: how many of the 7 stages pass, newest gate readings on them, one link, data age. */
V2.story = () => {
  const R7 = ['read', 'understand', 'extract', 'connect', 'knowledge', 'world-state', 'decision'], UNS = new Set(['Q36']);
  const stages = R7.map((id) => D.journey.find((j) => j.id === id)).filter(Boolean);
  const per = stages.map((st) => {
    const ms = D.gates.filter((g) => g.stage === st.id && g.last);
    const bad = ms.filter((g) => !g.last.pass && !UNS.has(g.id));
    return { st, ms, bad, ok: ms.length > 0 && !bad.length && !ms.some((g) => UNS.has(g.id)) };
  });
  const ok = per.filter((p) => p.ok).length, failing = per.filter((p) => p.bad.length).length;
  const seven = D.gates.filter((g) => R7.includes(g.stage) && g.last && g.last.ts).sort((a, b) => b.last.ts.localeCompare(a.last.ts));
  const stName = (id) => (D.journey.find((j) => j.id === id) || {}).name || id;
  const events = seven.slice(0, 3).map((g) => ({ text: `${stName(g.stage)}: ${g.id} ${g.last.pass ? 'passed' : UNS.has(g.id) ? 'unsure' : 'failed'}`, ts: g.last.ts, onclick: () => open('gate', g.id) }));
  const unsure = (p) => p.ms.filter((g) => UNS.has(g.id)).length, pass = (p) => p.ms.filter((g) => g.last.pass && !UNS.has(g.id)).length;
  const next = per.filter((p) => !p.ok).sort((a, b) => b.bad.length - a.bad.length || unsure(b) - unsure(a) || a.ms.length - b.ms.length).slice(0, 5).map((p) => ({
    text: p.st.name, tone: p.bad.length ? 'stop' : 'warn', rtone: p.bad.length ? 'stop' : 'warn',
    right: p.ms.length ? `${pass(p)} pass · ${p.bad.length} fail · ${unsure(p)} unsure` : 'no readings',
    onclick: () => (p.bad.length ? open('gate', p.bad[0].id) : open('stage', p.st.id)) }));
  const first = per.find((p) => p.bad.length) || per.find((p) => !p.ok);
  const tn = ok === per.length ? 'good' : failing ? 'stop' : 'warn';
  return V2.page(V2.strip({
    tone: tn,
    line: ok === per.length ? 'Ready: all 7 stages pass' : `Not ready: ${ok} of ${per.length} stages pass`,
    events,
    link: first ? { text: `Start with ${first.st.name}`, onclick: () => open('stage', first.st.id) } : { text: 'See the stages', onclick: () => go('map') },
    ts: seven[0] && seven[0].last.ts, staleMin: 1440,
  }), next.length ? V2.rows(next, 'What next') : null);
};
