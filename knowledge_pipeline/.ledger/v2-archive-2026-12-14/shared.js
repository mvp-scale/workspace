/* V2 shared pieces (owner 2026-12-14, PAGES-PLAN.md). Runs inside viewer.html scope: h(), set(), ago(), D, go(), open(), tone(), grp(), live() exist.
   Rule: top strip answers 4 things in 2 seconds: state now, last 3 events with 'x ago', one link to more, data age with stale flag. No raw dates on screen (dates only in title= hover text). */
const V2 = {};
V2.agoOr = (ts) => (ts ? ago(ts) : 'unknown');
/* asOf(ts, staleMin) -> {text, tone}: 'data 12 min old', tone good|warn|stop when older than staleMin (warn) or 3x staleMin (stop) */
V2.asOf = (ts, staleMin) => {
  if (!ts) return { text: 'data age unknown', tone: 'stop' };
  const m = (Date.now() - new Date(ts).getTime()) / 60000;
  return { text: ago(ts) === 'just now' ? 'data just now' : `data ${ago(ts).replace(' ago', '')} old`, tone: m > staleMin * 3 ? 'stop' : m > staleMin ? 'warn' : 'good', title: new Date(ts).toISOString() };
};
/* strip({tone, line, events:[{text, ts, tone?, onclick?}] (max 3), link:{text, onclick}, ts, staleMin}) -> the one top block of a v2 page */
V2.COL = { good: 'var(--good)', warn: 'var(--warn)', stop: 'var(--stop)', live: 'var(--accent)', quiet: 'var(--t3)' };
V2.strip = ({ tone: tn = 'quiet', line, events = [], link, ts, staleMin = 10 }) => {
  const a = V2.asOf(ts, staleMin), C = V2.COL, stale = a.tone !== 'good';
  return h('div', { class: 'card', 'data-v2': 'strip', style: `border-left:5px solid ${C[tn] || C.quiet};padding:18px 22px;margin-bottom:18px;display:grid;gap:14px;max-width:980px` },
    h('div', { style: 'display:flex;justify-content:space-between;align-items:flex-start;gap:16px' },
      h('div', { 'data-v2': 'state', style: 'font-size:22px;font-weight:650;line-height:1.25', text: line }),
      h('span', { 'data-v2': 'asof', title: a.title || null, style: `font-size:13px;white-space:nowrap;padding:3px 10px;border-radius:99px;border:1px solid ${C[a.tone]};color:${C[a.tone]}`, text: a.text + (stale ? ' · stale' : '') })),
    h('div', { 'data-v2': 'events', style: 'display:grid;gap:2px' }, events.slice(0, 3).map((e) => h(e.onclick ? 'button' : 'div', { class: 'item', 'data-v2': 'event', title: e.ts || null, style: 'text-align:left;display:flex;gap:14px;align-items:baseline;padding:7px 0;font-size:15px;border-top:1px solid var(--line)', onclick: e.onclick || null },
      h('span', { style: 'flex:1', text: e.text }), h('span', { style: 'color:var(--t2);white-space:nowrap;font-size:14px', text: e.ts ? ago(e.ts) : '' }))),
      events.length ? null : h('div', { 'data-v2': 'event', style: 'color:var(--t2);font-size:15px;padding:7px 0;border-top:1px solid var(--line)', text: 'nothing has happened here yet' })),
    link ? h('button', { class: 'link', 'data-v2': 'link', style: 'color:var(--accent);font-size:15px;justify-self:start', text: link.text + ' →', onclick: link.onclick }) : h('span'));
};
/* V2.rows([{text, right, tone, onclick}]) -> a plain list, one row each, 15px, for lists under the strip */
V2.rows = (rows, title) => h('div', { 'data-v2': 'rows', style: 'max-width:980px;display:grid;gap:0;margin-bottom:18px' }, title ? h('h3', { style: 'font-size:13px;color:var(--t2);text-transform:uppercase;letter-spacing:.04em;margin:6px 0', text: title }) : null,
  rows.map((r) => h(r.onclick ? 'button' : 'div', { class: 'item', style: 'text-align:left;display:flex;gap:14px;align-items:baseline;padding:8px 0;font-size:15px;border-top:1px solid var(--line)', onclick: r.onclick || null },
    r.tone ? h('span', { style: `color:${V2.COL[r.tone] || V2.COL.quiet}`, text: '●' }) : null, h('span', { style: 'flex:1', text: r.text }), r.right ? h('span', { style: `color:${V2.COL[r.rtone] || 'var(--t2)'};white-space:nowrap;font-size:14px`, text: r.right }) : null)));
/* events from task history + warnings: V2.taskEvents(kinds, n) -> newest n {text, ts}; kinds is a list from D.history kinds (start, done, verdict, block, drop, warning) */
V2.taskEvents = (kinds, n = 3) => (D.tasks || []).flatMap((t) => (t.history || []).filter((e) => kinds.includes(e.kind)).map((e) => ({ text: `${t.id} ${e.kind}: ${V2.cut(t.title, 60)}`, ts: e.ts, onclick: () => open('task', t.id) }))).sort((a, b) => (b.ts || '').localeCompare(a.ts || '')).slice(0, n);
V2.cut = (s, n) => ((s = s || ''), s.length <= n ? s : s.slice(0, n).replace(/\s+\S*$/, '') + '\u2026');
V2.page = (strip, ...rest) => h('div', { 'data-v2': 'page' }, strip, rest);
