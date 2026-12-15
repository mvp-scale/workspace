V2.rules = () => {
  const R = D.rules || { dayOne: [], enforced: [] }, W = D.warnings || [], rel = ((D.ratchet || {}).relaxations || []).length;
  const strict = new Set([...(R.dayOne || []), ...(R.enforced || [])]), warnOnly = W.filter((w) => !strict.has(w.rule)).length;
  const evs = (D.tasks || []).flatMap((t) => (t.history || []).filter((e) => e.kind === 'warning').map((e) => ({ text: `${t.id} broke ${e.rule || 'a rule'}`, ts: e.ts, onclick: () => open('task', t.id) })))
    .sort((a, b) => (b.ts || '').localeCompare(a.ts || '')).slice(0, 3);
  const top = W.slice().sort((a, b) => (b.count || 0) - (a.count || 0)).slice(0, 5)
    .map((w) => ({ text: w.rule, right: `${w.count || (w.tasks || []).length} tasks`, tone: 'warn', onclick: () => open('rule', w.rule) }));
  return V2.page(V2.strip({ tone: rel ? 'warn' : 'good', line: `${rel} bars lowered, ${strict.size} enforced, ${warnOnly} warn-only`, events: evs,
    link: { text: 'Full rules table', onclick: () => go('rules') }, ts: D.built, staleMin: 10 }),
    top.length ? V2.rows(top, 'Most often broken') : null,
    h('div', { 'data-v2': 'scope', style: 'color:var(--t3);font-size:13px', text: 'Scope: waiting for the owner' }));
};
