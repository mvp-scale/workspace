/* v2 Training page: strip + one list of the 3 fields. Reads TR (training/training.json, loaded by trainingTR() in viewer.html); safe when TR is undefined, null or errored. */
V2.training = () => {
  let T = null;
  try { if (typeof trainingTR === 'function') trainingTR(); } catch (e) { /* keep going */ }
  try { T = (typeof TR !== 'undefined' && TR && !TR.error) ? TR : null; } catch (e) { T = null; }
  const link = { text: 'Open the full Training record', onclick: () => go('training') };
  if (!T) return V2.page(V2.strip({ tone: 'quiet', line: 'Waiting for training data', events: [], link, ts: null, staleMin: 10080 }));
  const runs = T.runs || [], fams = [T.runs, T.kinds_runs, T.area_runs, T.learning_curves].map((l) => l || []);
  const active = fams.flat().some((r) => r && r.active);
  const bar = (typeof D !== 'undefined' && D && D.engine && D.engine.card && D.engine.card.bar) || 0.8;
  const best = (k) => Math.max(0, ...runs.map((r) => (r.sealed || {})[k] || 0));
  const fields = [['Topic', 'topic'], ['Story type', 'story_type'], ['Condition presence', 'presence_f1']].map(([n, k]) => ({ n, v: best(k) }));
  const clear = fields.filter((f) => f.v >= bar).length;
  const line = `${clear} of 3 fields clear the bar` + (active ? ', training now' : '');
  const WORDS = { replay: 'replay', diff: 'check', frozen: 'frozen test', score: 'score', scores: 'scores', sealed: 'sealed test', validate: 'check' };
  const plain = (f) => { // file name -> plain words, else 'training result'
    const stem = String(f || '').split('/').pop().replace(/\.\w+$/, '');
    const ws = stem.toLowerCase().split(/[_\-\s]+/).filter(Boolean);
    if (!ws.length || !ws.every((w) => WORDS[w])) return 'training result';
    const out = []; ws.forEach((w) => { if (!out.includes(WORDS[w])) out.push(WORDS[w]); });
    return out.join(' ');
  };
  const nm = (r) => String(r.task || r.id || r.head || r.label || '').slice(0, 40);
  const items = [
    ...fams.flat().filter((r) => r && r.updated).map((r) => ({ text: nm(r) ? `Training curve ${nm(r)}` : 'Training curve', ts: r.updated })),
    ...(T.recent_results || []).filter((r) => r && r.updated).map((r) => ({ text: plain(r.file), ts: r.updated }))
  ].filter((e) => !isNaN(new Date(e.ts).getTime())).sort((a, b) => b.ts.localeCompare(a.ts)).slice(0, 3)
    .map((e) => ({ ...e, onclick: () => go('training') }));
  const rows = fields.map((f) => ({ text: f.n, right: f.v ? Math.round(f.v * 100) + '%' : 'none', tone: f.v >= bar ? 'good' : 'stop', rtone: f.v >= bar ? 'good' : 'stop', onclick: () => go('training') }));
  return V2.page(V2.strip({ tone: active ? 'live' : 'quiet', line, events: items, link, ts: T.built || (items[0] && items[0].ts) || null, staleMin: 10080 }),
    V2.rows(rows, `Best score, bar ${Math.round(bar * 100)}%`));
};
