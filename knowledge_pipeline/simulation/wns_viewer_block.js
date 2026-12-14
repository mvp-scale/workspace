/*WNS-START*/
/* ---------- World news as one guided story (owner goal 2026-12-14, ledger L4762; redesign after the owner's feedback L4765 and the Opus design review, MM3-0944). Static evidence WNS = tallies of the newest full window + gap-register rows, built by simulation/world_news_original_build.py. Live part: the article walk-through is fetched from the simulation bench through ./sim/ (read-only forwarder in cp.mjs). One component (wnMount) is built once and survives the viewer's 30 s redraw. Controls never sit below content that changes: header bar, stage tabs, then a fixed-height panel. h() and textContent only; article text is never stored in this file. ---------- */
/*WNS-DATA-START*/const WNS = { n: 0, answered: {}, gaps: {}, deferred: {}, not_attached: {}, register: {}, gap_stage: {} };/*WNS-DATA-END*/
const WN_ST = [['read', 'Read', 'The article arrives and is checked against stories already seen.'], ['understand', 'Understand', 'Models answer topic, story type, place and condition; the decider says whether to trust each answer.'], ['extract', 'Extract', 'Names, places, amounts, dates and claims are pulled out of the text.'], ['connect', 'Connect', 'Names become entities and claims become assertions, linked up the topic tree.'], ['knowledge', 'Knowledge', 'What the whole window of stories has learned: developments, and what is new, reinforced or contested.'], ['world-state', 'World state', 'Which of the 26 world resources the story moves.'], ['decision', 'Decision', 'What changed, how sure, the evidence, and what is still unknown.']];
const WN_SRC = [['area:c1', 'Fiona the hippo'], ['area:mix', 'Gulf strikes + energy'], ['queue', 'Live news']];
const WN_L = [['ent', 'Entities', '#4f8ef7'], ['num', 'Numbers & time', '#e0a030'], ['clm', 'Claims', '#e07050'], ['who', 'Who said what', '#58b7e6'], ['cert', 'Negation & certainty', '#d9609a'], ['chg', 'Change signals', '#3fb68b'], ['evt', 'Events', '#9b7be0']];
const WN_GAPW = { NOT_ATTACHED: 'four stages are built but not attached to the fast chain', TOPIC_DISAGREE: 'the topic and its domain roll-up disagree', RERANK_DISAGREE: 'the re-ranker changed the first topic', DECIDER_ABSTAIN: 'the decider held back story type or topic', OVER_BUDGET: 'slower than the slowest-tenth budget', TEASER_ONLY: 'only the title and teaser were read', CHANGE_NO_CONDITION: 'change words found, but no condition named', BUNDLE_NO_SIZE: 'a change with no stated size', UNPLACED_HIGH: 'under half of the noun terms placed on the topic tree', LANDING_WEAK: 'topic landing below its answer line', LANDING_SPLIT: 'the story topic differs from the topic its sentences vote for', UNBOUND_HIGH: 'more than half of the facts found are unbound or invalid', WINDOW_CUT: 'the reader saw less than all of the text', FACTS_ZERO: 'no fact found', QUARANTINED: 'a fact failed the text check and was held back', INDEPENDENT_LOW: 'amounts or dates in the text that the fact finder missed', PLACE_DISAGREE: 'the place reader and place linker disagree', SYNDICATED: 'a copy of a story already seen' };
const WN_CSS = `.wn{padding:0;overflow:hidden}
.wn-head{display:flex;gap:10px;align-items:center;min-height:52px;padding:8px 12px;border-bottom:1px solid var(--line)}
.wn-art{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--t2);font-size:13px}
.wn-next{min-width:118px;text-align:center;border:0;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600}
.wn-next[aria-disabled=true]{opacity:.55;cursor:progress}
.wn-strip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;padding:8px 12px;border-bottom:1px solid var(--line);overflow-x:auto}
.wn-tab{display:flex;flex-direction:column;gap:5px;text-align:left;min-width:104px;height:64px;padding:7px 10px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--t1);font:inherit;cursor:pointer}
.wn-tab:hover{border-color:var(--t3)}
.wn-tab[aria-selected=true]{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset}
.wn-tab .nm{font-weight:600;font-size:13px;white-space:nowrap}
.wn-tab .st{font-size:11px;color:var(--c,var(--t3));white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wn-panel{display:grid;grid-template-columns:minmax(0,1fr) 300px;height:clamp(460px,64vh,680px)}
.wn-out,.wn-ev{overflow:auto;padding:12px 14px;min-width:0}
.wn-out{display:flex;flex-direction:column;gap:10px}.wn-out>*{flex:none}.wn-out>.wn-fill{flex:1 1 auto;min-height:140px}
.wn-ev{border-left:1px solid var(--line);background:color-mix(in srgb,var(--raised) 40%,var(--panel));font-size:13px}
.wn-ev h3{margin:12px 0 6px;font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:var(--t3);font-weight:600}.wn-ev h3:first-child{margin-top:0}
.wn-box{border:1px solid var(--line);border-radius:8px;padding:10px 12px;overflow:auto;white-space:pre-wrap;line-height:1.8;font-size:14px;min-height:0}
.wn-sk i{display:block;height:12px;border-radius:6px;background:var(--hair);margin:10px 0}
.wn-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:1000px){.wn-panel{grid-template-columns:1fr;height:auto}.wn-out{height:460px}.wn-ev{border-left:0;border-top:1px solid var(--line)}}`;
let WN = { src: 'area:c1', A: null, n: 0, busy: false, err: null, stage: 'read', off: new Set(), kn: {}, root: null, inside: false, scroll: { out: 0, ev: 0 }, steps: [] };
const wnPct = (a, b) => (b ? `${Math.round((100 * a) / b)}%` : '–');
const wnNm = (x) => String(x == null ? '' : x).split(':').slice(1).join(':') || String(x || '');
const wnF2 = (x) => (typeof x === 'number' ? x.toFixed(2) : String(x == null ? 'not answered' : x));
const wnPill = (t, c) => h('span', { class: `pill t-${c || 'good'}`, text: t });
const wnCard = (title, kids, extra) => h('div', { class: 'card', style: `padding:10px 12px;${extra || ''}` }, title ? h('div', { class: 'mt', style: 'text-transform:uppercase;letter-spacing:.06em;font-size:11px', text: title }) : null, kids);
const wnGrid = (kids, min) => h('div', { style: `display:grid;grid-template-columns:repeat(auto-fit,minmax(${min || 220}px,1fr));gap:10px` }, kids);
async function wnApi(p) { const r = await fetch('./sim/' + p, { cache: 'no-store' }); const j = await r.json(); if (!r.ok || j.error) throw new Error(j.error || `HTTP ${r.status}`); return j; }
const wnSay = (t) => { const s = document.getElementById('wn-say'); if (s) s.textContent = t; };

/* ----- evidence per stage (window tallies + this stage's opportunities) ----- */
function wnStageInfo(id, steps) {
  const n = WNS.n, g = WNS.gaps || {}, a = WNS.answered || {}, tot = steps.reduce((x, s) => x + (s.p50 || 0), 0) || 1;
  const ss = steps.filter((s) => STEP_STAGE[s.name] === id), ms = ss.reduce((x, s) => x + (s.p50 || 0), 0), partly = ss.some((s) => Object.keys(s.states || {}).some((k) => k !== 'ran'));
  const status = id === 'read' ? [(g.TEASER_ONLY || 0) / Math.max(1, n) < 0.1 ? 'read in full' : 'teasers', (g.TEASER_ONLY || 0) / Math.max(1, n) < 0.1 ? 'good' : 'warn'] : (!ss.length ? ['not live', 'warn'] : (partly || id === 'decision' || id === 'understand' ? ['partly', 'warn'] : ['runs', 'good']));
  const issue = { read: `${n - (g.TEASER_ONLY || 0)} of ${n} read in full; ${g.TEASER_ONLY || 0} teaser only.`, understand: `Topic answered for ${a.topic} of ${n}; change, size and traits for ${a.change}.`, extract: `${g.UNPLACED_HIGH || 0} of ${n} had under half their noun terms placed on the topic tree; claims deferred for ${(WNS.deferred || {}).claims_v1 || 0}.`, connect: `Identity and contradictions deferred to the slow clock for ${(WNS.deferred || {}).identity_g4 || 0} of ${n}.`, knowledge: 'Built over a finished window, not per story; no cross-window store yet.', 'world-state': 'Not in the live chain; resource moves carry no direction yet.', decision: `${g.DECIDER_ABSTAIN || 0} of ${n} stories had an answer held back.` }[id];
  const gs = Object.entries(g).filter(([k]) => (WNS.gap_stage || {})[k] === id).sort((p, q) => q[1] - p[1]);
  const opps = wnOppList().filter((o) => o.stages.includes(id));
  return { ms, share: ms / tot, status, issue, gaps: gs, opps, hasSteps: ss.length > 0 };
}
function wnPaintStrip() {
  const strip = document.getElementById('wn-strip'); if (!strip) return;
  strip.querySelectorAll('[role=tab]').forEach((b) => { const id = b.dataset.stage, on = id === WN.stage, i = WN_ST.findIndex((s) => s[0] === id), inf = wnStageInfo(id, WN.steps);
    b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1; b.className = `wn-tab t-${inf.status[1]}`;
    b.querySelector('.st').textContent = `${inf.status[0]}${inf.hasSteps ? ' · ' + Math.round(inf.share * 100) + '%' : ''}`;
    b.setAttribute('aria-label', `${WN_ST[i][1]}, step ${i + 1} of ${WN_ST.length}, ${inf.status[0]}`); const bar = b.querySelector('.seg i'); if (bar) bar.style.width = `${Math.min(100, Math.round(inf.share * 100))}%`; });
}
function wnSelect(id, focus) { WN.stage = id; wnPaintStrip(); wnPaintPanel(); if (focus) { const b = document.getElementById('wn-tab-' + id); if (b) b.focus(); } }

/* ----- the right column: this stage across the window ----- */
function wnEvidence(id) {
  const n = WNS.n, inf = wnStageInfo(id, WN.steps), i = WN_ST.findIndex((s) => s[0] === id), R = WNS.register || {}, a = WNS.answered || {};
  const bar = (v) => h('span', { class: 'seg', style: 'margin:3px 0 6px' }, h('i', { style: `width:${Math.min(100, v)}%;background:var(--accent)` }));
  const kids = [h('h3', { text: `Stage ${i + 1} of ${WN_ST.length} across ${n || '?'} stories` }), h('div', null, h('b', { text: WN_ST[i][1] }), ' ', wnPill(inf.status[0], inf.status[1])),
    h('div', { class: 'mt', style: 'margin-top:4px', text: inf.hasSteps ? `${Math.round(inf.ms)} ms median, ${Math.round(inf.share * 100)}% of the chain's time.` : (id === 'read' ? 'Not timed on its own.' : 'No timed step in the live chain.') }), inf.hasSteps ? bar(inf.share * 100) : null, h('div', { text: inf.issue })];
  if (id === 'understand' || id === 'decision') kids.push(h('h3', { text: 'Which fields get an answer' }), h('div', { style: 'display:grid;grid-template-columns:auto 1fr auto;gap:4px 8px;align-items:center' }, Object.entries(a).sort((p, q) => q[1] - p[1]).map(([f, v]) => [h('span', { text: f }), h('span', { class: 'seg' }, h('i', { style: `width:${n ? (100 * v) / n : 0}%;background:${v ? 'var(--accent)' : 'var(--stop)'}` })), h('span', { class: 'num', text: `${v}` })])));
  if (inf.gaps.length) kids.push(h('h3', { text: 'Why answers are lost here' }), h('div', { style: 'display:grid;grid-template-columns:1fr auto;gap:3px 8px' }, inf.gaps.map(([k, v]) => [h('span', { text: WN_GAPW[k] || k.toLowerCase().replace(/_/g, ' '), title: k }), h('span', { class: 'num', text: `${v} (${wnPct(v, n)})` })])));
  kids.push(h('h3', { text: 'What to improve here' }));
  if (!inf.opps.length) kids.push(h('div', { class: 'mt', text: 'No ranked opportunity for this stage.' }));
  inf.opps.forEach((o) => kids.push(h('div', { style: 'margin-bottom:10px' }, h('b', { text: o.t }), h('div', { class: 'mt', text: o.a != null ? `${o.a} of ${n} stories (${wnPct(o.a, n)})` : 'not counted per story' }), h('div', { text: o.ev }), o.ids.length ? h('div', { class: 'mt', style: 'margin-top:4px' }, o.ids.map((gid) => R[gid] ? h('div', { text: `${gid} (${R[gid].status ? R[gid].status.word : 'open'}): needs ${R[gid].needs}.` }) : null)) : h('div', { class: 'mt', text: 'No gap-register row yet.' }))));
  return kids.filter(Boolean);
}

/* ----- left zone: what this article produced ----- */
function wnOutput(A, id) {
  if (WN.err) return [h('div', { class: 'card', style: 'padding:10px 12px' }, h('div', { text: `Could not read an article: ${WN.err}.` }), h('div', { class: 'mt', text: 'This needs the console (8100) and the simulation bench (18770) running.' }), h('button', { class: 'tag', style: 'margin-top:8px;border:0;cursor:pointer', text: 'Try again', onclick: () => wnRead(false) }))];
  if (WN.busy) return [h('div', { class: 'wn-sk', role: 'presentation' }, [70, 95, 85, 60, 90, 75].map((w) => h('i', { style: `width:${w}%` })))];
  if (!A) return [h('div', { class: 'card', style: 'padding:12px 14px' }, h('b', { text: 'Pick a story, then press Next article.' }), h('div', { class: 'mt', style: 'margin-top:4px', text: 'Each tab above shows what that stage produced for the article. The column on the right shows how the stage does across the whole window.' }))];
  if (A.state !== 'traced') return [h('div', { class: 'card', style: 'padding:10px 12px', text: A.skip_reason || A.state })];
  return { read: wnPRead, understand: wnPUnderstand, extract: wnPExtract, connect: wnPConnect, knowledge: wnPKnowledge, 'world-state': wnPWorld, decision: wnPDecision }[id](A);
}
function wnPaintPanel() {
  const panel = document.getElementById('wn-panel'), out = panel && panel.querySelector('.wn-out'), ev = panel && panel.querySelector('.wn-ev'); if (!out) return;
  const i = WN_ST.findIndex((s) => s[0] === WN.stage); panel.setAttribute('aria-labelledby', 'wn-tab-' + WN.stage); panel.setAttribute('aria-busy', WN.busy ? 'true' : 'false');
  out.replaceChildren(...[h('div', { class: 'mt', text: WN_ST[i][2] })].concat(wnOutput(WN.A, WN.stage)).filter(Boolean)); ev.replaceChildren(...wnEvidence(WN.stage)); out.scrollTop = 0; ev.scrollTop = 0;
  const nx = document.getElementById('wn-next'); if (nx) nx.setAttribute('aria-disabled', WN.busy ? 'true' : 'false');
  const art = document.getElementById('wn-art'); if (art) art.textContent = WN.busy ? 'Reading an article…' : (WN.err ? 'No article' : (WN.A ? `Article ${WN.n}: ${WN.A.publisher || ''} | ${(WN.A.published || '').slice(0, 10)} | ${WN.A.title || ''}` : 'No article read yet'));
  document.querySelectorAll('#wn-src button').forEach((b) => { b.setAttribute('aria-pressed', b.dataset.src === WN.src ? 'true' : 'false'); b.className = `tag${b.dataset.src === WN.src ? ' on' : ''}`; });
}
async function wnRead(reset) {
  if (WN.busy) return; WN.busy = true; WN.err = null; wnSay('Reading an article'); wnPaintPanel();
  try {
    if (reset) { await wnApi('reset'); WN.n = 0; WN.A = null; }
    const j = await wnApi('sample?n=1&window=24h&pick=articles' + (WN.src === 'queue' ? '' : '&src=' + encodeURIComponent(WN.src)));
    if (j.tally && j.tally.error) throw new Error(j.tally.error);
    const a = (j.articles || [])[0]; if (!a) throw new Error('no article came back');
    WN.A = a; WN.n++; wnSay(`Article ${WN.n}: ${a.title || ''}`);
  } catch (e) { WN.err = e.message; wnSay('Could not read an article'); }
  WN.busy = false; wnPaintPanel(); wnRestoreFocus();
}
function wnPick(src) { if (WN.busy) return; WN.src = src; WN.A = null; WN.n = 0; WN.err = null; WN.stage = 'read'; wnPaintStrip(); wnRead(true); if (src !== 'queue') wnKnow(src).catch(() => {}); }

/* ----- stage panels (left zone) ----- */
function wnPRead(A) {
  const s = A.story || {}, r = A.read || {}, kind = s.kind === 'copy' ? ['a copy of a story already seen', 'warn'] : (s.kind === 'first' || s.kind === 'generic_title' || s.kind === 'no_key' ? ['a new story', 'good'] : ['already seen', 'warn']);
  return [h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap' }, wnPill(kind[0], kind[1]), wnPill(`${s.publishers || 1} publisher${(s.publishers || 1) === 1 ? '' : 's'}`, 'live'), wnPill(r.depth === 'full' ? `read in full, ${r.words || '?'} words` : `teaser only${r.reason ? ': ' + r.reason : ''}`, r.depth === 'full' ? 'good' : 'warn'), wnPill(`${Math.round(A.total_ms)} ms for the whole chain`, A.total_ms > 600 ? 'warn' : 'good')),
    h('div', { class: 'wn-box wn-fill', tabindex: 0, 'aria-label': 'Article text', text: A.text || '' })];
}
function wnPUnderstand(A) {
  const c = A.codes || {}, p = A.p || {}, d = A.decider || {}, top = (x) => (x && x[0] ? `${x[0][0]} ${wnF2(x[0][1])}` : 'not answered'), call = (o) => (String(o || '').startsWith('ANSWER') ? ['answered (provisional)', 'good'] : ['held back', 'warn']);
  const place = (p.place_linker_top || []).slice(0, 2).map((x) => (Array.isArray(x) ? x.join(' ') : String(x && x.name ? x.name : JSON.stringify(x)))).join(', ');
  return [wnGrid([
    wnCard('Topic', [h('b', { text: [c.l1_label, c.l2_label, c.node_label && c.node_label !== c.l2_label ? c.node_label : null].filter(Boolean).join(' › ') || 'not answered' }), h('div', { class: 'mt', text: `reader confidence ${wnF2(p.rerank_p)}; first pass ${wnF2(p.landing_p)}; ${p.topic_decision || ''}` })]),
    wnCard('Story type', [h('b', { text: top(p.story_type_top) }), h('div', { class: 'mt', text: (p.story_type_top || []).slice(1, 3).map((x) => `${x[0]} ${wnF2(x[1])}`).join('; ') })]),
    wnCard('Place', [h('b', { text: place || 'no place found' }), h('div', { class: 'mt', text: `fallback reader: ${top(p.place_student_top)}${p.place_student_answered ? '' : ' (below the answer line)'}` })]),
    wnCard('Condition', [h('b', { text: p.condition_present ? (p.condition_which || 'present') : 'none present' }), h('div', { class: 'mt', text: `present confidence ${wnF2(p.condition_present_conf)}; direction ${p.condition_direction || 'not answered'}` })]),
    wnCard('Area guess', [h('b', { text: top(p.area_top) }), h('div', { class: 'mt', text: (p.area_top || []).slice(1, 3).map((x) => `${x[0]} ${wnF2(x[1])}`).join('; ') })])], 200),
    h('table', { class: 'tt' }, h('tr', null, ['Field', 'The decider says'].map((t) => h('th', { text: t }))), Object.entries(d).map(([f, v]) => h('tr', null, h('td', { text: f }), h('td', null, wnPill(call(v.outcome)[0], call(v.outcome)[1]), v.marker ? h('span', { class: 'mt', style: 'margin-left:8px', text: v.marker }) : null))))];
}
function wnMarks(A) {
  const M = [], CL = ['triple', 'partial_claim', 'attribution'], map = { date: 'num', money: 'num', percent: 'num', quantity: 'num', attribution: 'who', quote: 'who', negation: 'cert', modal: 'cert', change: 'chg', event: 'evt' };
  for (const u of (A.units || [])) { if (CL.includes(u.type) || !(u.spans || []).length) continue; const layer = (u.type === 'amount' || u.type === 'date') ? 'num' : ((u.type === 'name' || u.type === 'place') ? 'ent' : null); if (!layer) continue; const drop = u.filter && !u.filter.kept;
    for (const s of ((u.mentions && u.mentions.length) ? u.mentions : u.spans)) M.push({ s: s.s, e: s.e, layer, title: `${u.ner_coarse || u.type}${drop ? ' (dropped: ' + u.filter.reason + ')' : ''}` }); }
  for (const [s, e, c] of ((A.scan || {}).spots || [])) if (map[c]) M.push({ s, e, layer: map[c], title: c });
  for (const x of ((A.items || {}).span_rules || [])) M.push({ s: x.s, e: x.e, layer: 'num', title: `span rule ${x.kind}` });
  for (const c of (A.claims || [])) for (const p of (c.spans || [])) { M.push({ s: p.s, e: p.e, layer: 'clm', title: `claim: ${c.subject || '?'} ${c.predicate || ''} (${c.fate})` }); if (p.role === 'speaker') M.push({ s: p.s, e: p.e, layer: 'who', title: 'speaker' }); }
  for (const b of ((A.items || {}).bundles || [])) if (b.span) M.push({ s: b.span[0], e: b.span[1], layer: 'chg', title: `${b.condition} ${b.direction}` });
  return M;
}
function wnPExtract(A) {
  const txt = A.text || '', all = wnMarks(A), M = all.filter((m) => !WN.off.has(m.layer)), L = txt.length, cuts = new Set([0, L]);
  M.forEach((m) => { cuts.add(Math.max(0, Math.min(L, m.s))); cuts.add(Math.max(0, Math.min(L, m.e))); });
  const pts = [...cuts].sort((a, b) => a - b), pri = ['ent', 'num', 'who', 'cert', 'chg', 'evt', 'clm'], box = h('div', { class: 'wn-box wn-fill', tabindex: 0, 'aria-label': 'Article text with highlights', style: 'line-height:2' });
  for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], seg = txt.slice(a, b), ms = M.filter((m) => m.s <= a && m.e >= b); if (!ms.length) { box.append(seg); continue; }
    const top = pri.map((l) => ms.find((m) => m.layer === l)).find(Boolean), col = WN_L.find((l) => l[0] === top.layer)[2], clm = ms.some((m) => m.layer === 'clm');
    box.append(h('span', { title: ms.map((m) => m.title).join(' | '), style: `background:${col}33;border-bottom:2px solid ${clm && top.layer !== 'clm' ? WN_L[2][2] : col};border-radius:3px;padding:0 1px`, text: seg })); }
  const chips = h('div', { class: 'chips', style: 'margin:0', role: 'group', 'aria-label': 'Highlight layers' }, WN_L.map(([k, name, col]) => { const ct = k === 'clm' ? ((A.claims_funnel || {}).shown != null ? A.claims_funnel.shown : (A.claims || []).length) : all.filter((m) => m.layer === k).length, on = !WN.off.has(k); return h('button', { class: `tag${on ? ' on' : ''}`, 'aria-pressed': on ? 'true' : 'false', title: 'show or hide this layer', 'data-wn': 'layer-' + k, style: on ? `background:${col};color:#04201d` : '', onclick: () => { on ? WN.off.add(k) : WN.off.delete(k); WN.focusKey = 'layer-' + k; wnPaintPanel(); wnRestoreFocus(); } }, `${name} ${ct}`); }));
  const ex = (k) => { const seen = new Set(), out = []; for (const m of all.filter((q) => q.layer === k)) { const t = txt.slice(m.s, m.e).trim().slice(0, 28); if (t && !seen.has(t)) { seen.add(t); out.push(t); } if (out.length >= 6) break; } return out.join(' · ') || 'none found'; };
  const cl = (A.claims || []).filter((c) => !String(c.fate || '').startsWith('dropped')).slice(0, 6), f = A.claims_funnel || {};
  const more = h('details', { class: 'det' }, h('summary', { text: `What each layer found · claims ${f.found != null ? f.found : '?'} found, ${f.kept != null ? f.kept : '?'} kept, ${f.dropped != null ? f.dropped : '?'} dropped` }),
    wnGrid(WN_L.filter((l) => l[0] !== 'clm').map(([k, name]) => wnCard(name, [h('b', { text: `${all.filter((m) => m.layer === k).length} found` }), h('div', { class: 'mt', text: ex(k) })])), 200),
    cl.length ? h('ul', { style: 'margin:8px 0 0 18px' }, cl.map((c) => h('li', { text: `${c.subject || '(no subject)'} ${c.predicate || ''} → ${String(c.value || '(no value)').slice(0, 80)}  [${c.fate}${c.resolved_from ? '; ' + c.resolved_from.pronoun + ' → ' + c.resolved_from.to : ''}]` }))) : null);
  return [chips, box, more];
}
function wnPConnect(A) {
  const g = A.g4; if (!g) return [h('div', { class: 'card', text: 'No connection record for this article.' })];
  const asr = (g.assertions || []).filter((x) => x.kind === 'claim'), ent = g.entities || [], label = (x) => `${wnNm(x.subj)} ${x.surface || x.pred} ${x.obj ? wnNm(x.obj) : (x.obj_text || '')}`.trim();
  const chip = (x) => { const at = x.attrs || {}, c = []; (at.amount || []).slice(0, 2).forEach((m) => c.push(m.text)); (at.time || []).slice(0, 1).forEach((t) => c.push(t.label || t.text)); if (at.place) c.push(at.place); if (at.modality === 'predicted') c.push('predicted'); return c.join(' · '); };
  return [h('div', { text: `${ent.length} entities (${ent.filter((e) => e.new).length} new, ${ent.filter((e) => !e.new).length} already known) and ${asr.length} assertions (${asr.filter((x) => x.new).length} new, ${asr.filter((x) => !x.new).length} reinforced what the window already knew).` }),
    wnGrid([wnCard('Entities (placed on the topic tree)', h('table', { class: 'tt' }, ent.slice(0, 12).map((e) => h('tr', null, h('td', { text: e.canon }), h('td', { class: 'mt', style: 'white-space:nowrap', text: e.type }), h('td', null, e.new ? wnPill('new', 'good') : wnPill('known', 'quiet')), h('td', { class: 'mt', text: (e.iptc && e.iptc.path) || 'not placed' }))))),
      wnCard('Assertions', h('table', { class: 'tt' }, asr.slice(0, 10).map((x) => h('tr', null, h('td', null, label(x), chip(x) ? h('div', { class: 'mt', text: chip(x) }) : null), h('td', null, x.new ? wnPill('new', 'good') : wnPill(`reinforced (${x.publishers})`, 'live'))))))], 330),
    ent.length > 12 || asr.length > 10 ? h('div', { class: 'mt', text: `Showing the first ${Math.min(12, ent.length)} entities and ${Math.min(10, asr.length)} assertions.` }) : null];
}
async function wnKnow(key) { if (WN.kn[key]) return WN.kn[key]; const [k, d] = await Promise.all([wnApi('knowledge?src=' + encodeURIComponent(key)), wnApi('developments?src=' + encodeURIComponent(key))]); WN.kn[key] = { k: k.knowledge, d }; return WN.kn[key]; }
function wnPKnowledge(A) {
  if (WN.src === 'queue') return [h('div', { class: 'card', style: 'padding:10px 12px', text: 'Knowledge is built over a finished window of stories, so it is not available for live queue articles. This is itself a finding: live news reaches Connect, and Knowledge only forms after a window is consolidated.' })];
  const key = WN.src, box = h('div', { id: 'wn-kn', role: 'presentation' }, h('div', { class: 'wn-sk' }, [60, 90, 75].map((w) => h('i', { style: `width:${w}%` }))));
  wnKnow(key).then((v) => { const n = document.getElementById('wn-kn'); if (n && WN.stage === 'knowledge' && WN.src === key) n.replaceWith(wnKnBody(v, WN.A || A)); }).catch((e) => { const n = document.getElementById('wn-kn'); if (n) n.textContent = `Knowledge did not load: ${e.message}`; });
  return [box];
}
function wnKnBody({ k, d }, A) {
  const f = k.funnel || {}, c = k.counters || {}, gr = k.growth || [], devs = d.developments || [];
  const W = 300, H = 80, mx = Math.max(1, ...gr.map((g) => g.assertions)), xx = (i) => 6 + ((W - 12) * i) / Math.max(1, gr.length - 1), yy = (v) => H - 8 - ((H - 16) * v) / mx;
  const spark = h('svg', { viewBox: `0 0 ${W} ${H}`, style: 'width:100%;max-width:380px;height:auto', role: 'img', 'aria-label': 'assertions known after each article' }, h('polyline', { fill: 'none', stroke: 'var(--live)', 'stroke-width': 2, points: gr.map((g, i) => `${xx(i).toFixed(1)},${yy(g.assertions).toFixed(1)}`).join(' ') }), h('polyline', { fill: 'none', stroke: 'var(--warn)', 'stroke-width': 2, points: gr.map((g, i) => `${xx(i).toFixed(1)},${yy(g.reinforced * 4).toFixed(1)}`).join(' ') }));
  const mine = devs.find((x) => JSON.stringify(x.members || []).includes((A && A.id) || '#none'));
  const big = (t) => h('div', { class: 'num', style: 'font-size:22px;line-height:1.1;font-weight:650', text: String(t) });
  return h('div', { id: 'wn-kn', style: 'display:flex;flex-direction:column;gap:10px' }, wnGrid([wnCard('Articles read', [big(f.observations), h('div', { class: 'mt', text: `${k.publishers} publishers, as of ${k.as_of} (PROVISIONAL)` })]), wnCard('Assertions known', [big(f.assertions), h('div', { class: 'mt', text: `${f.concepts} concepts` })]), wnCard('Reinforced', [big(c.reinforced && c.reinforced.n), h('div', { class: 'mt', text: 'said again by another source' })]), wnCard('Contested', [big(c.contested && c.contested.n), h('div', { class: 'mt', text: `${(c.bridging && c.bridging.n) || 0} bridge to another story` })])], 140),
    wnCard('How it grew', [spark, h('div', { class: 'mt', text: `Blue: assertions known after each of ${gr.length} articles. Amber: reinforced (x4).` })]),
    k.answer && (k.answer.statements || []).length ? wnCard('Sourced answer', h('div', { text: String(k.answer.statements[0].text).split(' [')[0] })) : null,
    h('div', { text: mine ? `This article belongs to the development: "${mine.title}"` : 'This article is not in a named development (thin, or a copy).', style: 'font-weight:600' }),
    h('table', { class: 'tt' }, h('tr', null, ['Development', 'Certainty', 'Articles', 'Owners', 'Days'].map((t) => h('th', { text: t }))), devs.map((x) => h('tr', { style: x === mine ? 'font-weight:600' : '' }, h('td', { text: `${x.title} (${x.title_publisher})` }), h('td', { text: x.certainty_word || '' }), h('td', { text: String(x.articles) }), h('td', { text: String(x.owners) }), h('td', { text: String(x.days) })))));
}
function wnPWorld(A) {
  const w = A.world || {}, res = w.resources || [], ev = new Map((w.events || []).map((e) => [e.name, e])), dir = (s) => (s > 0 ? 'up' : (s < 0 ? 'down' : 'moved, no direction'));
  const tiles = res.map((r) => { const e = ev.get(r.name); return h('div', { class: 'card', style: `padding:7px 9px;${e ? 'border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset' : 'opacity:.6'}` }, h('div', { class: 'mt', style: 'text-transform:uppercase;font-size:10px;letter-spacing:.06em', text: r.group }), h('b', { style: 'font-size:12.5px', text: r.name }), h('div', { class: 'mt', text: e ? `${dir(e.signed)} · weight ${Number(e.talk).toFixed(2)}` : `${r.state || '–'} in this window` })); });
  return [h('div', { text: w.counted ? `${ev.size} of ${res.length} world resources moved by this article. Landing decision: ${String(w.decision || 'none').startsWith('ANSWER') ? 'answered (provisional)' : 'held back'}.` : 'This article is counted once and moves nothing (a copy, or a story already counted).' }), wnGrid(tiles, 170),
    h('div', { class: 'mt', text: 'Outlined tiles were touched by this article. Unoutlined tiles show how the resource is moving across the window. Most moves have no direction yet, so read them as "in play".' })];
}
function wnPDecision(A) {
  const g = A.g4 || {}, asr = (g.assertions || []).filter((x) => x.kind === 'claim'), nw = asr.filter((x) => x.new).length, w = A.world || {}, d = A.decider || {};
  const ans = Object.entries(d).filter(([, v]) => String(v.outcome).startsWith('ANSWER')).map(([f]) => f), held = Object.entries(d).filter(([, v]) => !String(v.outcome).startsWith('ANSWER')).map(([f]) => f);
  const U = (A.units || []).filter((u) => u.sent_text && u.merge && (!u.filter || u.filter.kept)), best = U.find((u) => u.merge.result === '+EVIDENCE') || U[0], c = A.codes || {};
  const nope = (A.stages || []).filter((s) => s.state === 'not_attached' || s.state === 'deferred').map((s) => s.name);
  return [wnGrid([
    wnCard('What changed', [h('b', { text: `${nw} new · ${asr.length - nw} reinforced assertions` }), h('div', { class: 'mt', text: `${(g.entities || []).filter((e) => e.new).length} new entities; ${w.counted ? (w.events || []).length + ' world resources moved' : 'no world resources moved'}` })]),
    wnCard('How sure', [h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap' }, ans.map((f) => wnPill(`${f} answered`, 'good')), held.map((f) => wnPill(`${f} held back`, 'warn'))), h('div', { class: 'mt', style: 'margin-top:6px', text: `topic: ${c.node_label || c.l2_label || 'none'}, confidence ${wnF2((A.p || {}).rerank_p)}` })]),
    wnCard('Evidence', best ? [h('div', { text: `"${String(best.sent_text).slice(0, 220)}"` }), h('div', { class: 'mt', text: `${A.publisher} | ${A.title}` })] : h('div', { class: 'mt', text: 'No evidence sentence for this article.' }))], 240),
    wnCard('What to do with it', [h('div', { text: ans.length ? `Use, as provisional: ${ans.join(', ')}.` : 'Nothing is answered for this article.' }), held.length ? h('div', { text: `Do not use: ${held.join(', ')} (held back).` }) : null, (A.gaps || []).length ? h('div', { class: 'mt', style: 'margin-top:6px', text: 'Still unknown: ' + A.gaps.map((x) => WN_GAPW[x] || x.toLowerCase().replace(/_/g, ' ')).join('; ') + '.' }) : null, nope.length ? h('div', { class: 'mt', text: `Not run in the fast chain: ${nope.join(', ')}.` }) : null])];
}

/* ----- opportunities (ranked by the share of stories affected) ----- */
function wnOppList() {
  const n = WNS.n, g = WNS.gaps || {}, a = WNS.answered || {}, dfr = WNS.deferred || {};
  if (!n) return [];
  const L = [
    { s: 'Understand', stages: ['understand'], t: 'Change, size and traits are never answered', a: n - Math.max(a.change, a.size, a.traits), ev: `Answered on ${a.change}, ${a.size} and ${a.traits} of ${n}; ${g.CHANGE_NO_CONDITION || 0} stories have a change word with no condition and ${g.BUNDLE_NO_SIZE || 0} a change with no size.`, ids: ['G4'] },
    { s: 'Understand', stages: ['understand'], t: 'Four built models are not used in the fast chain', a: g.NOT_ATTACHED || 0, ev: `Function, factuality, time and novelty exist but are not called on ${g.NOT_ATTACHED || 0} of ${n} stories.`, ids: ['G3'] },
    { s: 'Extract and Connect', stages: ['extract', 'connect'], t: 'Claims, identity and contradictions only run on the slow clock', a: dfr.claims_v1 || 0, ev: `Deferred for ${dfr.claims_v1 || 0} of ${n} stories, so the live chain has no claims, identity or contradictions.`, ids: ['G7', 'G11'] },
    { s: 'Understand', stages: ['understand'], t: 'Most stories have under half of their words placed on the topic tree', a: g.UNPLACED_HIGH || 0, ev: `On ${g.UNPLACED_HIGH || 0} of ${n} stories the pack placed under half of the noun terms. The placement is never scored.`, ids: ['G32'] },
    { s: 'Understand', stages: ['understand'], t: 'The topic answer and its roll-up disagree', a: g.TOPIC_DISAGREE || 0, ev: `${g.TOPIC_DISAGREE || 0} stories where the topic and its domain roll-up disagree, ${g.RERANK_DISAGREE || 0} where the re-ranker changed the first topic; topic answered for ${a.topic} of ${n}.`, ids: ['G6'] },
    { s: 'Decision', stages: ['decision'], t: 'Too many stories run over the time budget', a: g.OVER_BUDGET || 0, ev: `${g.OVER_BUDGET || 0} of ${n} stories ran over the budget.`, ids: ['G22'] },
    { s: 'World state', stages: ['world-state'], t: 'World state is not in the live chain and moves have no direction', a: null, ev: 'Not counted per story: the register scores no resource above chance and the stage is not in the live chain.', ids: ['G19', 'G20'] },
    { s: 'Knowledge', stages: ['knowledge'], t: 'Developments and the same-event join are weak', a: null, ev: 'Not counted per story: the register records developments failing against headline-only and a same-event join well under its bar.', ids: ['G15', 'G13'] }];
  return L.sort((p, q) => (q.a == null ? -1 : q.a) - (p.a == null ? -1 : p.a));
}
function wnOpps() {
  const n = WNS.n, L = wnOppList();
  if (!L.length) return h('div', { class: 'card empty', text: 'No tally yet.' });
  return h('div', { class: 'card', style: 'padding:6px 14px' }, L.map((o, i) => h('button', { class: 'item', title: 'Show this stage in the walkthrough above', onclick: () => { wnSelect(o.stages[0], true); const r = document.getElementById('wn'); if (r) r.scrollIntoView({ block: 'nearest' }); } },
    h('span', { class: 'num', style: 'width:18px;color:var(--t3)', text: `${i + 1}` }),
    h('span', null, h('span', { class: 'ti', style: 'font-weight:600', text: o.t }), ' ', wnPill(o.s, 'quiet'), h('span', { class: 'mt', style: 'margin-left:8px', text: o.a != null ? `${o.a} of ${n} stories (${wnPct(o.a, n)})` : 'not counted per story' }),
      o.a != null ? h('span', { class: 'seg', style: 'margin:5px 0 3px' }, h('i', { style: `width:${(100 * o.a) / n}%;background:var(--warn)` })) : null, h('span', { class: 'mt', style: 'display:block', text: o.ev })))));
}

/* ----- the page parts ----- */
function wnVerdict(W) {
  const n = WNS.n, a = WNS.answered || {}, B = (W && W.budget) || { p50: 300, p90: 600 }, opp = wnOppList()[0], slow = W && (W.p50 > B.p50 || W.p90 > B.p90);
  const big = (t, c) => h('div', { class: `big num${c ? ' t-' + c : ''}`, style: c ? 'color:var(--c);font-size:26px' : 'font-size:26px', text: t });
  return h('div', { class: 'sec grid3', style: 'grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin-top:0' },
    tile('Speed', W ? h('div', null, big(`${Math.round(W.p50)} ms`, slow ? 'warn' : 'good'), h('div', { class: 'mt', text: `${slow ? 'Not fast enough yet' : 'Fast enough'}: median against a ${B.p50} ms budget; slowest tenth ${Math.round(W.p90)} ms against ${B.p90}.` })) : h('div', { class: 'mt', text: 'No window record yet.' })),
    tile('Answers', n ? h('div', null, big(`${a.topic} of ${n}`, 'warn'), h('div', { class: 'mt', text: `topics answered; story type ${a.story_type}; change, size and traits ${a.change + a.size + a.traits === 0 ? 'none' : a.change + ', ' + a.size + ', ' + a.traits}. All provisional.` })) : h('div', { class: 'mt', text: 'No window tally yet.' })),
    tile('Best next step', opp ? h('div', null, h('div', { style: 'font-size:15px;font-weight:650;line-height:1.3', text: opp.t }), h('div', { class: 'mt', text: opp.a != null ? `${opp.a} of ${n} stories` : 'not counted per story' })) : h('div', { class: 'mt', text: 'none ranked' })));
}
function wnRestoreFocus() { if (!WN.inside || !WN.root) return; const k = WN.focusKey, el = k ? WN.root.querySelector(`[data-wn="${k}"]`) : null; if (el && document.activeElement !== el) el.focus({ preventScroll: true }); }
function wnRestore() { const out = WN.root && WN.root.querySelector('.wn-out'), ev = WN.root && WN.root.querySelector('.wn-ev'); if (out) out.scrollTop = WN.scroll.out; if (ev) ev.scrollTop = WN.scroll.ev; wnRestoreFocus(); }
function wnMount(steps) {
  WN.steps = steps;
  if (WN.root) { wnPaintStrip(); const ev = WN.root.querySelector('.wn-ev'); if (ev) { const t = ev.scrollTop; ev.replaceChildren(...wnEvidence(WN.stage)); ev.scrollTop = t; } requestAnimationFrame(wnRestore); return WN.root; }
  if (!document.getElementById('wn-css')) document.head.append(h('style', { id: 'wn-css', text: WN_CSS }));
  const tabs = WN_ST.map(([id, name], i) => h('button', { role: 'tab', id: 'wn-tab-' + id, 'data-stage': id, 'data-wn': 'tab-' + id, 'aria-controls': 'wn-panel', 'aria-selected': 'false', tabindex: '-1', class: 'wn-tab', onclick: () => { WN.focusKey = 'tab-' + id; wnSelect(id); } }, h('span', { class: 'nm', text: `${i + 1} ${name}` }), h('span', { class: 'st', text: '' }), h('span', { class: 'seg' }, h('i', { style: 'width:0;background:var(--accent)' }))));
  const strip = h('div', { id: 'wn-strip', class: 'wn-strip', role: 'tablist', 'aria-label': 'Pipeline stages' }, tabs);
  strip.addEventListener('keydown', (e) => { const i = WN_ST.findIndex((s) => s[0] === WN.stage); let j = null; if (e.key === 'ArrowRight') j = (i + 1) % WN_ST.length; else if (e.key === 'ArrowLeft') j = (i + WN_ST.length - 1) % WN_ST.length; else if (e.key === 'Home') j = 0; else if (e.key === 'End') j = WN_ST.length - 1; if (j == null) return; e.preventDefault(); WN.focusKey = 'tab-' + WN_ST[j][0]; wnSelect(WN_ST[j][0], true); });
  const src = h('div', { id: 'wn-src', class: 'chips', style: 'margin:0', role: 'group', 'aria-label': 'Story source' }, WN_SRC.map(([k, t]) => h('button', { class: 'tag', 'data-src': k, 'data-wn': 'src-' + k, 'aria-pressed': 'false', text: t, onclick: () => { WN.focusKey = 'src-' + k; wnPick(k); } })));
  const next = h('button', { id: 'wn-next', class: 'tag on wn-next', 'data-wn': 'next', 'aria-disabled': 'false', text: 'Next article', onclick: () => { WN.focusKey = 'next'; if (!WN.busy) wnRead(false); } });
  const panel = h('div', { id: 'wn-panel', class: 'wn-panel', role: 'tabpanel', tabindex: '-1', 'aria-labelledby': 'wn-tab-read' }, h('div', { class: 'wn-out' }), h('aside', { class: 'wn-ev', 'aria-label': 'This stage across the window' }));
  panel.querySelector('.wn-out').addEventListener('scroll', (e) => { WN.scroll.out = e.target.scrollTop; }); panel.querySelector('.wn-ev').addEventListener('scroll', (e) => { WN.scroll.ev = e.target.scrollTop; });
  WN.root = h('div', { id: 'wn', class: 'sec' }, h('h2', { text: 'Follow one story through the pipeline' }), h('div', { class: 'card wn' }, h('div', { class: 'wn-head' }, src, h('span', { id: 'wn-art', class: 'wn-art', text: 'No article read yet' }), next), strip, panel), h('div', { id: 'wn-say', class: 'wn-sr', role: 'status', 'aria-live': 'polite' }));
  WN.root.addEventListener('focusin', (e) => { WN.inside = true; if (e.target.dataset && e.target.dataset.wn) WN.focusKey = e.target.dataset.wn; });
  document.addEventListener('focusin', (e) => { if (WN.root && !WN.root.contains(e.target)) WN.inside = false; });
  document.addEventListener('mousedown', (e) => { if (WN.root && !WN.root.contains(e.target)) WN.inside = false; });
  requestAnimationFrame(() => { wnPaintStrip(); wnPaintPanel(); }); return WN.root;
}
/*WNS-END*/
