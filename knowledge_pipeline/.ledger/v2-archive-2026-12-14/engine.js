/* V2 Engine page: how many scored fields clear their bar, newest readings, one link to the full Engine view. */
V2.engine = () => {
  const wf = (f) => (typeof wnField === 'function' ? wnField(f) : String(f).replace(/_/g, ' ')), E = D.engine || {}, bar = (E.card && E.card.bar) || 0.8, pct = (v) => `${Math.round(v * 1000) / 10}%`;
  const M = (E.measures || []).filter((x) => x.field && x.agree != null);
  const vs = []; M.forEach((x) => { if (!vs.includes(x.version)) vs.push(x.version); });
  const cell = {}; M.forEach((x) => { const k = `${x.field}|${x.version}`; if (!cell[k] || String(x.ts) > String(cell[k].ts)) cell[k] = x; });
  const fields = [...new Set(M.map((x) => x.field))];
  const latest = (f) => { const have = vs.filter((v) => cell[`${f}|${v}`]); return have.length ? cell[`${f}|${have[have.length - 1]}`] : null; };
  const clear = fields.filter((f) => { const l = latest(f); return l && l.lo != null && l.lo >= bar; });
  const newest = (E.measures || []).filter((x) => x.ts).sort((a, b) => String(b.ts).localeCompare(String(a.ts)));
  const events = newest.slice(0, 3).map((m) => ({ text: `${wf(m.field || m.gate)} ${m.version || ''}: ${pct(m.agree)}`.replace(/\s+/g, ' '), ts: m.ts, onclick: () => open('gate', m.gate) }));
  const ts = newest.length ? newest[0].ts : null;
  const none = !fields.length;
  const miss = fields.map(latest).filter((l) => l && !(l.lo != null && l.lo >= bar)).sort((a, b) => a.agree - b.agree).slice(0, 5)
    .map((l) => ({ text: wf(l.field), right: pct(l.agree), tone: l.agree < bar * 0.75 ? 'stop' : 'warn', rtone: l.agree < bar * 0.75 ? 'stop' : 'warn', onclick: () => open('gate', l.gate) }));
  return V2.page(V2.strip({
    tone: none ? 'quiet' : clear.length === fields.length ? 'good' : clear.length ? 'warn' : 'stop',
    line: none ? 'No engine scores recorded yet' : `${clear.length} of ${fields.length} scored fields clear the ${pct(bar)} bar`,
    events, ts, staleMin: 1440,
    link: { text: 'Full engine view', onclick: () => go('engine') },
  }), miss.length ? V2.rows(miss, 'Look next') : null);
};
