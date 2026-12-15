/* v2 Work: counts line, newest 3 task events, one list of in-progress cards with one chip each. */
V2.workChip = (t) => {
  const notes = (t.notes || []).filter((n) => /^(VERDICT|SCORE)/.test(n));
  const last = notes.length ? notes[notes.length - 1] : '';
  if (last) {
    if (/Card result: FAIL|line \d+[^;.]{0,160}?\bFAIL\b/.test(last)) return 'scored fail, waits close';
    if (/\bPASS\b|Card passes/.test(last)) return 'scored pass, waits close';
  }
  const steps = t.steps || [], done = steps.filter((s) => s.done).length;
  const hist = (t.history || []).map((e) => e.ts).filter(Boolean).sort();
  const lastTs = hist.length ? hist[hist.length - 1] : null;
  const idle = !lastTs || Date.now() - new Date(lastTs).getTime() > 48 * 3600 * 1000;
  return idle || !steps.length ? 'idle over 48 h' : `running ${done} of ${steps.length}`;
};
V2.work = () => {
  const T = D.tasks || [];
  const prog = T.filter((t) => t.status === 'in_progress');
  const ready = T.filter((t) => t.status === 'ready').length;
  const need = (D.attention || []).length;
  const short = (t) => `${t.id} ${V2.cut(t.title, 44)}`;
  const events = V2.taskEvents(['done', 'verdict', 'start'], 3).map((e) => ({ ...e, text: e.text.replace(/^(\S+ \S+: ).*$/, (m, a) => a + V2.cut(m.slice(a.length), 28)) }));
  const rows = prog.map((t) => { const c = V2.workChip(t); return { text: short(t), right: c, rtone: /pass/.test(c) ? 'good' : /fail/.test(c) ? 'stop' : 'quiet', onclick: () => open('task', t.id) }; });
  rows.push({ text: `${ready} ready cards \u2192`, onclick: () => go('work') });
  return V2.page(V2.strip({ tone: need ? 'warn' : 'live', line: `${prog.length} in progress, ${ready} ready, ${need} need you`, events,
    link: { text: 'Work page', onclick: () => go('work') }, ts: D.built, staleMin: 10 }),
  V2.rows(rows));
};
