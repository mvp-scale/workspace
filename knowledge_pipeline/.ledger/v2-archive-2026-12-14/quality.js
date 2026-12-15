V2.quality = () => {
  const G = D.gates || [], N = G.length;
  const ok = (g) => !!g.last && g.last.pass === true && !(typeof UNSURE !== 'undefined' && UNSURE.has(g.id));
  const pass = G.filter(ok).length;
  const short = (s, n) => String(s || '').split(/\s+/).slice(0, n).join(' ');
  const reads = G.filter((g) => g.last && g.last.ts).map((g) => ({ g, ts: g.last.ts })).sort((a, b) => b.ts.localeCompare(a.ts));
  const events = reads.slice(0, 3).map(({ g, ts }) => ({ text: `${g.id} ${g.last.pass ? 'passed' : 'missed'}: ${short(g.last.value, 3)}`, ts, onclick: () => open('gate', g.id) }));
  const newest = reads.length ? reads[0].ts : null;
  const strip = V2.strip({ tone: pass === N ? 'good' : 'warn', line: `${pass} of ${N} checks pass`, events, link: { text: 'Full Quality page', onclick: () => go('quality') }, ts: newest, staleMin: 4320 });
  const next = G.filter((g) => !ok(g)).sort((a, b) => ((a.last && a.last.ts) || '').localeCompare((b.last && b.last.ts) || '')).slice(0, 5)
    .map((g) => ({ text: `${g.id} ${short(g.dimension || g.test, 4)}`, right: short(g.last && g.last.value, 8) || 'not read yet', tone: 'warn', onclick: () => open('gate', g.id) }));
  return V2.page(strip, next.length ? V2.rows(next, 'Look at next') : null, h('div', { 'data-v2': 'focus', style: 'color:var(--t3);font-size:13px', text: 'Focus question: waiting for the owner' }));
};
