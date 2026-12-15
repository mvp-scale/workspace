V2.live = () => {
  const END = new Set(['done', 'failed', 'stopped', 'lost', 'idle']);
  const late = (r) => { if (r.state === 'idle' || r.state === 'waiting') return false; const e = Number(r.every_s), lim = r.service ? 15 : e > 0 ? Math.max(10, e * 2.5 / 60) : 10; return (Date.now() - new Date(r.updated).getTime()) / 60000 > lim; };
  const all = (D.live || []).filter((r) => !END.has(r.state) && r.job !== 'health');
  /* same rule as the old page: hide batch-* jobs while an API job (not batch/poller) runs */
  const run = all.filter((r) => !(/^batch-/.test(r.job) && all.some((o) => !/^(batch-|poller)/.test(o.job) && /API/.test(o.where || ''))));
  const lateN = run.filter(late).length;
  const newest = (D.live || []).map((r) => r.updated).filter(Boolean).sort().pop() || null;
  const done = (D.history || []).filter((r) => END.has(r.state) && r.ended && r.job !== 'health').sort((a, b) => String(b.ended).localeCompare(String(a.ended))).slice(0, 3);
  const res = { done: 'done', failed: 'failed', stopped: 'stopped', lost: 'lost track', idle: 'finished' };
  const bad = done.some((r) => r.state === 'failed');
  const line = run.length ? `${run.length} running, ${lateN ? lateN + ' late' : 'all on time'}` : 'Nothing running';
  const events = done.map((r) => ({ text: `${r.job}: ${res[r.state] || r.state}`, ts: r.ended, onclick: () => go('live') }));
  const rows = run.slice(0, 5).map((r) => ({ text: r.job, right: r.started ? `up ${ago(r.started).replace(' ago', '')}` : (r.where || ''), tone: late(r) ? 'warn' : 'live', onclick: () => go('live') }));
  return V2.page(V2.strip({ tone: bad ? 'stop' : lateN ? 'warn' : run.length ? 'live' : 'quiet', line, events, link: { text: 'All runs and history', onclick: () => go('live') }, ts: newest, staleMin: 10 }), rows.length ? V2.rows(rows, 'Running now') : null);
};
