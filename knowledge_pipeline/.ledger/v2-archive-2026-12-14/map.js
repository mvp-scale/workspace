/* V2 Map: state = capabilities conquered + movement in 7 days, derived from D.tasks (status now, history for 7 days ago). */
V2.mapCalc = () => {
  const J = D.journey || [], T = D.tasks || [], cut = Date.now() - 7 * 864e5, rank = { none: 0, explored: 1, conquered: 2 };
  const caps = J.flatMap((s) => (s.domains || []).flatMap((d) => (d.capabilities || []).map((c) => ({ id: c.id, name: c.name }))));
  const isDrop = (t) => t.status === 'dropped' || t.label === 'Dropped', isGood = (t) => t.status === 'passed';
  const t0 = (t) => Math.min(...(t.history || []).map((e) => new Date(e.ts).getTime()).filter((x) => x === x), Date.now());
  /* task state at the cutoff by replaying its own history: not yet filed, dropped, passed, or in play (not passed) */
  const was = (t) => {
    if (t0(t) > cut) return 'absent';
    let s = 'open';
    (t.history || []).filter((e) => new Date(e.ts).getTime() <= cut).sort((a, b) => (a.ts < b.ts ? -1 : 1)).forEach((e) => { if (e.kind === 'drop') s = 'drop'; else if (e.kind === 'start' || e.kind === 'done') s = 'open'; else if (e.kind === 'verdict') s = /pass/i.test(e.text || '') ? 'good' : 'open'; });
    return s;
  };
  const lvl = (ts, st) => { const lv = ts.filter((t) => st(t) !== 'drop' && st(t) !== 'absent'); return !lv.length ? 'none' : lv.every((t) => st(t) === 'good') ? 'conquered' : 'explored'; };
  const nowSt = (t) => (isDrop(t) ? 'drop' : isGood(t) ? 'good' : 'open');
  const rows = caps.map((c) => { const ts = T.filter((t) => t.capability === c.id), b = lvl(ts, was), a = lvl(ts, nowSt);
    const last = Math.max(0, ...ts.flatMap((t) => (t.history || []).filter((e) => ['start', 'done', 'verdict', 'drop', 'task'].includes(e.kind)).map((e) => new Date(e.ts).getTime()).filter((x) => x > cut)));
    const lv = ts.filter((t) => !isDrop(t)), lastAny = Math.max(0, ...lv.flatMap((t) => (t.history || []).map((e) => new Date(e.ts).getTime()).filter((x) => x === x)));
    return { c, b, a, ts: last ? new Date(last).toISOString() : null, live: lv.length, good: lv.filter(isGood).length, lastAny }; });
  const changed = rows.filter((r) => r.a !== r.b);
  const newest = T.flatMap((t) => (t.history || []).map((e) => e.ts)).filter(Boolean).sort().pop();
  return { rows, changed, total: caps.length, conquered: rows.filter((r) => r.a === 'conquered').length, newest, rank };
};
V2.map = () => {
  const m = V2.mapCalc(), n = m.changed.length;
  const events = m.changed.sort((x, y) => (y.ts || '').localeCompare(x.ts || '')).slice(0, 3).map((r) => ({ text: `${r.c.name}: ${r.b === 'none' ? 'untouched' : r.b} to ${r.a === 'none' ? 'untouched' : r.a}`, ts: r.ts, onclick: () => open('cap', r.c.id) }));
  const next = m.rows.filter((r) => r.live && r.a !== 'conquered').sort((x, y) => y.lastAny - x.lastAny).slice(0, 5).map((r) => ({ text: r.c.name, right: `${r.good} of ${r.live} tasks passed`, tone: r.good ? 'warn' : 'stop', onclick: () => open('cap', r.c.id) }));
  const line = `${m.conquered} of ${m.total} conquered${n < 3 ? `; only ${n} in 7 days` : `; ${n} changed in 7 days`}`;
  return V2.page(V2.strip({ tone: n >= 3 ? 'live' : 'warn', line, events, link: { text: 'Open the full Map', onclick: () => go('map') }, ts: m.newest, staleMin: 10 }), next.length ? V2.rows(next, 'What next') : null);
};
