/*WNS-START*/
/* ---------- World news as one guided story (owner goal 2026-12-14, ledger L4762; redesign after the owner's feedback L4765 and the Opus design review, MM3-0944). Static evidence WNS = tallies of the newest full window + gap-register rows, built by simulation/world_news_original_build.py. Live part: the article walk-through is fetched from the simulation bench through ./sim/ (read-only forwarder in cp.mjs). One component (wnMount) is built once and survives the viewer's 30 s redraw. Controls never sit below content that changes: header bar, stage tabs, then a fixed-height panel. h() and textContent only; article text is never stored in this file. ---------- */
/*WNS-DATA-START*/const WNS = { n: 0, answered: {}, gaps: {}, deferred: {}, not_attached: {}, register: {}, gap_stage: {} };/*WNS-DATA-END*/
const WN_ST = [
['read', 'Read', 'The machine takes in a news article, cleans the text and checks whether it has met this story before.', 'It fetches the page, strips menus and adverts, cuts the text into slices, and compares the headline with stories it has already seen.'],
['understand', 'Understand', 'It works out what the story is about, whether it states facts or opinion, where it happens, and whether something is changing.', 'Small language models read the text. Each gives an answer and a confidence score. A "decider" only gives an answer when it is trustworthy enough.'],
['extract', 'Extract', 'It pulls out the facts written in the text: who, what, where, when, how much, and who said it.', 'Fixed rules find dates, amounts and quotes. A named-entity tagger (NER) labels people, places and organisations. Sentence rules turn text into subject, verb, object claims.'],
['connect', 'Connect', 'It joins the facts together and files each claim under a topic.', 'The same name in two sentences becomes one entity. Each claim becomes an assertion placed on the international news topic list (IPTC) with the help of the WordNet dictionary.'],
['knowledge', 'Knowledge', 'It combines many articles: a second source saying the same thing strengthens a fact, a source that disagrees makes it contested.', 'Assertions are compared across a window (a batch of stories read together). Related stories group into developments.'],
['world-state', 'World state', 'It asks which parts of the world the story touches, such as money, energy, food or health.', 'The topic and the kind of change decide which of 26 world resources are touched. Direction (up or down) is not known yet.'],
['decision', 'Decision', 'It sums up what changed, how sure we are, the evidence, and what we still do not know.', 'An answer the machine is not confident in is not given. Saying "not answered" is better than guessing.']];
const WN_SRC = [['area:c1', 'Fiona the hippo'], ['area:mix', 'Gulf strikes + energy'], ['window', 'Newest window'], ['queue', 'Live news']];
const WN_L = [['ent', 'Entities', '#4f8ef7', 'solid 2px', 'people, places and organisations named in the text'], ['num', 'Numbers & time', '#e0a030', 'dashed 2px', 'amounts, percentages and dates'], ['clm', 'Claims', '#e07050', 'dotted 2px', 'statements of who did what'], ['who', 'Who said what', '#58b7e6', 'double 3px', 'speakers, quotes and attributions'], ['cert', 'Negation & certainty', '#d9609a', 'wavy', 'words like not, may or will that show how sure the text is'], ['chg', 'Change signals', '#3fb68b', 'solid 4px', 'words that say something rose, fell or was delayed'], ['evt', 'Events', '#9b7be0', 'dotted 4px', 'event words such as strike or visit']];
const WN_GLOSS = [['Knowledge pipeline', 'A machine that reads news articles one after another, picks out the facts, links them to what is already known, and ends with a decision a person can act on.'], ['Window', 'A batch of stories read together. Knowledge and speed are measured per window.'], ['Entity and NER', 'An entity is a person, place or organisation named in the text. NER (named-entity recognition) is the step that finds and labels them.'], ['Claim and assertion', 'A claim is a statement in the text, such as who did what. An assertion is a claim that has been tidied and filed so it can be compared with other articles.'], ['Topic tree (IPTC)', 'An international list of news topics, from broad (economy) to narrow (inflation). Claims are filed under it with the help of the WordNet dictionary.'], ['Confidence and the decider', 'Each model gives an answer and a confidence score. A decider checks the score and only lets an answer through when it is trustworthy enough.'], ['Answered and not answered', 'An answer is provisional: it may be wrong. Not answered means the machine chose not to guess, either because it was not confident enough or because that kind of answer is not trusted yet.'], ['Reinforced and contested', 'A fact is reinforced when a second source says the same thing, and contested when a source disagrees.'], ['Development', 'A group of articles about the same new turn in a story.'], ['World resource', 'One of 26 parts of the world a story can touch, such as money, energy, food or health.'], ['Slow clock', 'Work that is too slow for the live chain and is done later, over a finished window.'], ['Median and slowest 10%', 'The median is the typical story: half are faster, half slower. The slowest 10% is the time that nine in ten stories beat.']];
const WN_GAPW = { NOT_ATTACHED: 'four stages are built but not attached to the fast chain', TOPIC_DISAGREE: 'the topic and its domain roll-up disagree', RERANK_DISAGREE: 'the re-ranker changed the first topic', DECIDER_ABSTAIN: 'the decider held back story type or topic', OVER_BUDGET: 'slower than the slowest-tenth budget', TEASER_ONLY: 'only the title and teaser were read', CHANGE_NO_CONDITION: 'change words found, but no condition named', BUNDLE_NO_SIZE: 'a change with no stated size', UNPLACED_HIGH: 'under half of the noun terms placed on the topic tree', LANDING_WEAK: 'topic landing below its answer line', LANDING_SPLIT: 'the story topic differs from the topic its sentences vote for', UNBOUND_HIGH: 'more than half of the facts found are unbound or invalid', WINDOW_CUT: 'the reader saw less than all of the text', FACTS_ZERO: 'no fact found', QUARANTINED: 'a fact failed the text check and was held back', INDEPENDENT_LOW: 'amounts or dates in the text that the fact finder missed', PLACE_DISAGREE: 'the place reader and place linker disagree', SYNDICATED: 'a copy of a story already seen' };
const WN_CSS = `.wn{padding:0;overflow:hidden;container-type:inline-size}.wn-strip,.wn-out,.wn-ev,.wn-box,.wn-gloss{scrollbar-color:var(--t3) transparent}
.wn-head{display:flex;gap:10px;align-items:center;min-height:46px;padding:8px 12px;border-bottom:1px solid var(--line)}
.wn-art{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--t2);font-size:13px}
.wn-next{min-width:118px;text-align:center;border:0;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600}
.wn-next[aria-disabled=true]{opacity:.55;cursor:progress}
.wn-strip{display:grid;grid-template-columns:repeat(7,minmax(128px,1fr));gap:6px;padding:8px 12px 10px;border-bottom:1px solid var(--line);overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}
.wn-tab{display:flex;flex-direction:column;gap:5px;text-align:left;min-width:128px;scroll-snap-align:start;height:62px;padding:6px 10px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--t1);font:inherit;cursor:pointer}
.wn-tab:hover{border-color:var(--t3)}
.wn-tab[aria-selected=true]{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset}
.wn-tab .nm{display:flex;justify-content:space-between;gap:6px;font-weight:600;font-size:13px;white-space:nowrap}.wn-tab .pc{font-weight:500;font-size:11px;color:var(--t3)}
.wn-tab .st{font-size:11px;color:var(--c,var(--t3));white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wn-panel{display:grid;grid-template-columns:minmax(0,1fr) 300px;height:clamp(400px,62vh,680px)}
.wn-out,.wn-ev{overflow:auto;scrollbar-gutter:stable;padding:12px 14px;min-width:0}
.wn-ph{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;height:56px;padding:6px 14px;border-bottom:1px solid var(--line)}
.wn-ph-t{min-width:0;display:flex;flex-direction:column;gap:2px;overflow:hidden}.wn-ph-t b{font-size:14px;text-wrap:balance}.wn-ph-t span{color:var(--t2);font-size:13px;line-height:1.35;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wn-ns{flex:none;border:0;cursor:pointer;font:inherit;font-size:12.5px;font-weight:600;white-space:nowrap}
.wn-intro h3{margin:0 0 4px;font-size:15px;text-wrap:balance}.wn-intro p{margin:4px 0;color:var(--t2);max-width:78ch;text-wrap:pretty}
.wn-flow{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:8px 0}.wn-flow i{font-style:normal;color:var(--t3)}
.wn-gloss{max-width:min(620px,92vw);max-height:76vh;overflow:auto;padding:16px 20px;border:1px solid var(--line);border-radius:var(--r);background:var(--panel);color:var(--t1);box-shadow:var(--shadow)}.wn-gloss h3{margin:0 0 10px;font-size:15px}.wn-gloss dt{font-weight:600;margin-top:10px}.wn-gloss dd{margin:2px 0 0;color:var(--t2);text-wrap:pretty}
.wn-help{display:flex;gap:8px 10px;align-items:center;flex-wrap:wrap;min-height:34px;margin:6px 0 8px;font-size:13px}.wn-help-t{color:var(--t2)}.wn-stat{white-space:nowrap}
.wn-leg{display:flex;gap:4px 14px;flex-wrap:wrap;font-size:12px;color:var(--t2)}.wn-leg span{white-space:nowrap}
.wn-out{display:flex;flex-direction:column;gap:10px}.wn-out>*{flex:none}.wn-out>.wn-fill{flex:1 1 auto;min-height:140px}
.wn-ev{border-left:1px solid var(--line);background:color-mix(in srgb,var(--raised) 40%,var(--panel));font-size:13px}
.wn-ev h3{margin:12px 0 6px;font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:var(--t3);font-weight:600}.wn-ev h3:first-child{margin-top:0}
.wn-box{border:1px solid var(--line);border-radius:8px;padding:10px 12px;overflow:auto;white-space:pre-wrap;line-height:1.8;font-size:14px;min-height:0}
.wn-out .tt td,.wn-out .tt th{padding:3px 10px 3px 0;font-size:12.5px}.wn-out .tt{margin-top:2px}
.wn-sk i{display:block;height:12px;border-radius:6px;background:var(--hair);margin:10px 0}
.wn-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@container (max-width: 1000px){.wn-ph{height:68px}.wn-ph-t span{white-space:normal}}
@container (max-width: 820px){.wn-tab .pc{display:none}.wn-panel{grid-template-columns:1fr;height:auto}.wn-out{height:440px}.wn-ev{border-left:0;border-top:1px solid var(--line)}.wn-ph{height:auto;min-height:68px}}`;
let WN = { src: 'area:c1', A: null, n: 0, busy: false, err: null, stage: 'read', off: new Set(), kn: {}, root: null, inside: false, scroll: { out: 0, ev: 0 }, steps: [], fold: {}, cmore: false };
const wnGapText = (k) => WN_GAPW[k] || `another reason (${String(k).toLowerCase().replace(/_/g, ' ')})`;
const wnWhy = (o) => (String(o || '').includes('LOW_CONFIDENCE') ? 'not confident enough' : (String(o || '').includes('NOT_ADMITTED') ? 'this kind of answer is not trusted yet' : 'no reason recorded'));
const wnCut = (s, n) => { s = String(s || ''); return s.length > n ? s.slice(0, n).replace(/\s+\S*$/, '') + '…' : s; };
const WN_FIELD = { story_type: 'story type', topic: 'topic', topic_node: 'narrow topic', change: 'what is changing', size: 'size of the change', traits: 'traits' };
const WN_STEP = { windows: 'cuts the text into slices for the models', scan_dates: 'finds dates, amounts and quotes in the text', facts: 'pulls out facts: amounts, dates, names', independent_counter: 'counts amounts and dates separately, to check the fact finder', tags_bundles: 'finds change words such as rising or falling', place_linker: 'links place names to countries', area_function: 'guesses the subject area and whether it is fact or opinion', domain_rollup: 'rolls the topic up to a broad domain', topic_landing: 'guesses the topic on the news topic tree', condition: 'works out what is changing and which way', place_student: 'a fallback reader for the world region', structure_pack: 'places the story words on the topic tree (WordNet)', decider: 'decides which answers are trustworthy enough', ner_fewnerd: 'labels people, places and organisations (NER)' };
const wnField = (f) => WN_FIELD[f] || String(f).replace(/_/g, ' ');
const wnFold = (key, summary, kids) => { const d = h('details', { class: 'det' }, h('summary', { text: summary }), kids); d.open = !!WN.fold[key]; d.addEventListener('toggle', () => { WN.fold[key] = d.open; }); return d; };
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
  const status = id === 'read' ? [(g.TEASER_ONLY || 0) / Math.max(1, n) < 0.1 ? 'working' : 'mostly teasers', (g.TEASER_ONLY || 0) / Math.max(1, n) < 0.1 ? 'good' : 'warn'] : (!ss.length ? ['not running live', 'warn'] : (partly || id === 'decision' || id === 'understand' ? ['partly working', 'warn'] : ['working', 'good']));
  const issue = { read: `${n - (g.TEASER_ONLY || 0)} of ${n} read in full; ${g.TEASER_ONLY || 0} teaser only.`, understand: `Topic answered for ${a.topic} of ${n}; change, size and traits for ${a.change}.`, extract: `${g.UNPLACED_HIGH || 0} of ${n} had under half their noun terms placed on the topic tree; claims deferred for ${(WNS.deferred || {}).claims_v1 || 0}.`, connect: `Identity and contradictions deferred to the slow clock for ${(WNS.deferred || {}).identity_g4 || 0} of ${n}.`, knowledge: 'Built over a finished window, not per story; no cross-window store yet.', 'world-state': 'Not in the live chain; resource moves carry no direction yet.', decision: `${g.DECIDER_ABSTAIN || 0} of ${n} stories had an answer held back.` }[id];
  const gs = Object.entries(g).filter(([k]) => (WNS.gap_stage || {})[k] === id).sort((p, q) => q[1] - p[1]);
  const opps = wnOppList().filter((o) => o.stages.includes(id));
  return { ms, share: ms / tot, status, issue, gaps: gs, opps, hasSteps: ss.length > 0 };
}
function wnPaintStrip() {
  const strip = document.getElementById('wn-strip'); if (!strip) return;
  strip.querySelectorAll('[role=tab]').forEach((b) => { const id = b.dataset.stage, on = id === WN.stage, i = WN_ST.findIndex((s) => s[0] === id), inf = wnStageInfo(id, WN.steps);
    b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1; b.className = `wn-tab t-${inf.status[1]}`;
    b.querySelector('.st').textContent = inf.status[0]; b.querySelector('.pc').textContent = inf.hasSteps ? `${Math.round(inf.share * 100)}%` : '';
    b.title = inf.hasSteps ? `${WN_ST[i][1]}: ${inf.status[0]}; ${Math.round(inf.share * 100)}% of the processing time` : `${WN_ST[i][1]}: ${inf.status[0]}`;
    b.setAttribute('aria-label', `${WN_ST[i][1]}, step ${i + 1} of ${WN_ST.length}, ${inf.status[0]}${inf.hasSteps ? ', ' + Math.round(inf.share * 100) + ' percent of the time' : ''}`); const bar = b.querySelector('.seg i'); if (bar) bar.style.width = `${Math.min(100, Math.round(inf.share * 100))}%`; });
}
function wnSelect(id, focus) { WN.stage = id; wnPaintStrip(); wnPaintPanel(); if (focus) { const b = document.getElementById('wn-tab-' + id); if (b) b.focus(); } }

/* ----- the right column: this stage across the window ----- */
function wnEvidence(id) {
  const n = WNS.n, inf = wnStageInfo(id, WN.steps), i = WN_ST.findIndex((s) => s[0] === id), R = WNS.register || {}, a = WNS.answered || {};
  const bar = (v) => h('span', { class: 'seg', style: 'margin:3px 0 6px' }, h('i', { style: `width:${Math.min(100, v)}%;background:var(--accent)` }));
  const kids = [h('h3', { text: 'How this step works' }), h('div', { style: 'text-wrap:pretty;color:var(--t2)', text: WN_ST[i][3] }), h('h3', { text: `Stage ${i + 1} of ${WN_ST.length} across ${n || '?'} stories` }), h('div', null, h('b', { text: WN_ST[i][1] }), ' ', wnPill(inf.status[0], inf.status[1])),
    h('div', { class: 'mt', style: 'margin-top:4px', text: inf.hasSteps ? `${Math.round(inf.ms)} ms median, ${Math.round(inf.share * 100)}% of the chain's time.` : (id === 'read' ? 'Not timed on its own.' : 'No timed step in the live chain.') }), inf.hasSteps ? bar(inf.share * 100) : null, h('div', { text: inf.issue })];
  if (id === 'understand' || id === 'decision') kids.push(h('h3', { text: 'Which fields get an answer' }), h('div', { style: 'display:grid;grid-template-columns:auto 1fr auto;gap:4px 8px;align-items:center' }, Object.entries(a).sort((p, q) => q[1] - p[1]).map(([f, v]) => [h('span', { text: f === 'traits' ? 'traits (not defined yet)' : wnField(f) }), h('span', { class: 'seg' }, h('i', { style: `width:${n ? (100 * v) / n : 0}%;background:${v ? 'var(--accent)' : 'var(--stop)'}` })), h('span', { class: 'num', text: `${v}` })])));
  if (inf.gaps.length) kids.push(h('h3', { text: 'Why answers are lost here' }), h('div', { style: 'display:grid;grid-template-columns:1fr auto;gap:3px 8px' }, inf.gaps.map(([k, v]) => [h('span', { text: wnGapText(k), title: k }), h('span', { class: 'num', text: `${v} (${wnPct(v, n)})` })])));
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
  out.replaceChildren(...wnOutput(WN.A, WN.stage).filter(Boolean)); ev.replaceChildren(...wnEvidence(WN.stage)); out.scrollTop = 0; ev.scrollTop = 0;
  const pt = document.getElementById('wn-ph-t'); if (pt) pt.replaceChildren(h('b', { text: `Step ${i + 1} of ${WN_ST.length} · ${WN_ST[i][1]}` }), h('span', { text: WN_ST[i][2] }));
  const ns = document.getElementById('wn-ns'), nxt = WN_ST[i + 1]; if (ns) { ns.textContent = nxt ? `Next step: ${nxt[1]} →` : ''; ns.style.visibility = nxt ? 'visible' : 'hidden'; ns.tabIndex = nxt ? 0 : -1; ns.setAttribute('aria-hidden', nxt ? 'false' : 'true'); }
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
  const c = A.codes || {}, p = A.p || {}, d = A.decider || {}, top = (x) => (x && x[0] ? `${x[0][0]} ${wnF2(x[0][1])}` : 'not answered'), call = (o) => (String(o || '').startsWith('ANSWER') ? ['answered (provisional)', 'good'] : ['not answered', 'quiet']);
  const place = (p.place_linker_top || []).slice(0, 2).map((x) => (Array.isArray(x) ? x.join(' ') : String(x && x.name ? x.name : JSON.stringify(x)))).join(', ');
  return [wnGrid([
    wnCard('Topic · place on the topic tree', [h('b', { text: c.node_label || c.l2_label || 'not answered' }), h('div', { class: 'mt', text: `under ${c.l1_label || '–'}; confidence ${wnF2(p.rerank_p)}` })]),
    wnCard('Story type · fact or opinion', [h('b', { text: top(p.story_type_top) }), h('div', { class: 'mt', text: (p.story_type_top || []).slice(1, 2).map((x) => `then ${x[0]} ${wnF2(x[1])}`).join('') })]),
    wnCard('Place · where it happens', [h('b', { text: place || 'no place found' }), h('div', { class: 'mt', text: `region guess ${top(p.place_student_top)}${p.place_student_answered ? '' : ' (low)'}` })]),
    wnCard('Condition · what is changing', [h('b', { text: p.condition_present ? (p.condition_which || 'present') : 'none present' }), h('div', { class: 'mt', text: `confidence ${wnF2(p.condition_present_conf)}; direction ${p.condition_direction || 'not answered'}` })]),
    wnCard('Area · broad subject', [h('b', { text: top(p.area_top) }), h('div', { class: 'mt', text: (p.area_top || []).slice(1, 2).map((x) => `then ${x[0]} ${wnF2(x[1])}`).join('') })])], 136),
    h('table', { class: 'tt' }, h('tr', null, ['Question about the article', 'The decider says', 'Why'].map((t) => h('th', { text: t }))), Object.entries(d).map(([f, v]) => h('tr', null, h('td', { text: wnField(f) }), h('td', null, wnPill(call(v.outcome)[0], call(v.outcome)[1])), h('td', { class: 'mt', text: String(v.outcome).startsWith('ANSWER') ? 'confident enough, but still provisional' : wnWhy(v.outcome) })))),];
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
    const top = pri.map((l) => ms.find((m) => m.layer === l)).find(Boolean), L0 = WN_L.find((l) => l[0] === top.layer), col = L0[2], clm = ms.some((m) => m.layer === 'clm');
    box.append(h('span', { title: ms.map((m) => m.title).join(' | '), style: `background:${col}33;${L0[3] === 'wavy' ? `text-decoration:underline wavy ${col};text-underline-offset:4px` : `border-bottom:${L0[3]} ${col}`};border-radius:3px;padding:0 1px${clm && top.layer !== 'clm' ? ';box-shadow:0 -2px 0 0 ' + WN_L[2][2] + ' inset' : ''}`, text: seg })); }
  const chips = h('div', { class: 'chips', style: 'margin:0', role: 'group', 'aria-label': 'Highlight layers' }, WN_L.map(([k, name, col, ln, mean]) => { const ct = k === 'clm' ? ((A.claims_funnel || {}).shown != null ? A.claims_funnel.shown : (A.claims || []).length) : all.filter((m) => m.layer === k).length, on = !WN.off.has(k); return h('button', { class: `tag${on ? ' on' : ''}`, 'aria-pressed': on ? 'true' : 'false', title: `${mean}. Click to show or hide.`, 'data-wn': 'layer-' + k, style: on ? `background:${col};color:#04201d` : '', onclick: () => { on ? WN.off.add(k) : WN.off.delete(k); WN.focusKey = 'layer-' + k; wnPaintPanel(); wnRestoreFocus(); } }, `${name} ${ct}`); }));
  const ex = (k) => { const seen = new Set(), out = []; for (const m of all.filter((q) => q.layer === k)) { const t = txt.slice(m.s, m.e).trim().slice(0, 28); if (t && !seen.has(t)) { seen.add(t); out.push(t); } if (out.length >= 6) break; } return out.join(' · ') || 'none found'; };
  const cl = (A.claims || []).filter((c) => !String(c.fate || '').startsWith('dropped')).slice(0, 6), f = A.claims_funnel || {};
  const more = wnFold('layers', `What each layer means and found · claims ${f.found != null ? f.found : '?'} found, ${f.kept != null ? f.kept : '?'} kept, ${f.dropped != null ? f.dropped : '?'} dropped`,[
    h('div', { class: 'mt', style: 'margin:8px 0', text: 'Entity types found: ' + (() => { const c = {}; (A.units || []).filter((u) => u.type === 'name' && (!u.filter || u.filter.kept)).forEach((u) => { const k = u.ner_coarse || u.ner || 'other'; c[k] = (c[k] || 0) + 1; }); return Object.entries(c).sort((p, q) => q[1] - p[1]).slice(0, 6).map(([k, v]) => `${k} ${v}`).join(' · ') || 'none'; })() }),
    wnGrid(WN_L.filter((l) => l[0] !== 'clm').map(([k, name, col, ln, mean]) => wnCard(name, [h('b', { text: `${all.filter((m) => m.layer === k).length} found` }), h('div', { class: 'mt', text: mean }), h('div', { class: 'mt', text: ex(k) })])), 200),
    cl.length ? h('ul', { style: 'margin:8px 0 0 18px' }, cl.map((c) => h('li', { text: `${c.subject || '(no subject)'} ${c.predicate || ''} → ${String(c.value || '(no value)').slice(0, 80)}  [${c.fate}${c.resolved_from ? '; ' + c.resolved_from.pronoun + ' → ' + c.resolved_from.to : ''}]` }))) : null]);
  return [chips, h('div', { class: 'wn-leg' }, WN_L.map(([k, name, col, ln, mean]) => h('span', null, h('i', { style: `display:inline-block;width:16px;height:9px;margin-right:5px;background:${col}33;${ln === 'wavy' ? 'border-bottom:2px dotted ' + col : 'border-bottom:' + ln + ' ' + col}` }), `${name}`))), box, more];
}
const WN_UP = { exact: ['exact name', '', 1.9, 0.95], wordnet: ['WordNet dictionary', '7 3', 1.6, 0.9], sentence: ['same sentence as a topic word', '2 3', 1.9, 0.9], 'article-topic': ['article topic (a guess)', '', 1, 0.4], 'type-map': ['kind of name', '8 3 2 3', 1.3, 0.7] };
const WN_TYPE = { person: 'person', org: 'organisation', place: 'place', facility: 'facility', concept: 'idea', event: 'event', object: 'thing' };
function wnPConnect(A) {
  const g = A.g4; if (!g) return [h('div', { class: 'card', text: 'No connection record for this article.' })];
  const E = new Map((g.entities || []).map((e) => [e.id, e])), nodes = g.nodes || {}, edges = g.edges || [], claims = (g.assertions || []).filter((x) => x.kind === 'claim');
  const showA = claims.slice(0, WN.cmore ? 9 : 6), aIds = new Set(showA.map((x) => x.id)), said = edges.filter((e) => e.via === 'attribution' && aIds.has(e.b));
  const deg = new Map(), bump = (id) => deg.set(id, (deg.get(id) || 0) + 1);
  showA.forEach((x) => { bump(x.subj); if (x.obj) bump(x.obj); }); said.forEach((e) => bump(e.a));
  let showE = [...deg.keys()].filter((id) => E.has(id)).map((id) => E.get(id)).sort((p, q) => (deg.get(q.id) || 0) - (deg.get(p.id) || 0)).slice(0, WN.cmore ? 14 : 8);
  if (showE.length < 6) (g.entities || []).filter((e) => !deg.has(e.id)).slice(0, 6 - showE.length).forEach((e) => showE.push(e));
  const topicOf = (e) => (e.iptc && e.iptc.node) || null, pathOf = (e) => (e.iptc && e.iptc.path) || '~';
  showE.sort((p, q) => pathOf(p).localeCompare(pathOf(q)) || String(p.canon).localeCompare(String(q.canon)));
  const eIds = new Set(showE.map((e) => e.id)), RH = 24, top0 = 40, ey = new Map(showE.map((e, i) => [e.id, top0 + i * RH]));
  const tmap = new Map(); showE.forEach((e) => { const t = topicOf(e); if (t) { if (!tmap.has(t)) tmap.set(t, []); tmap.get(t).push(ey.get(e.id)); } });
  let ty = [...tmap.entries()].map(([t, ys]) => [t, ys.reduce((a, b) => a + b, 0) / ys.length]).sort((p, q) => p[1] - q[1]); let prev = -1e9; ty = ty.map(([t, y]) => { y = Math.max(y, prev + 34); prev = y; return [t, y]; }); const tY = new Map(ty);
  const want = new Map(); showA.forEach((x) => { const ys = [x.subj, x.obj].filter((i) => eIds.has(i)).map((i) => ey.get(i)).concat(said.filter((s) => s.b === x.id && eIds.has(s.a)).map((s) => ey.get(s.a))); want.set(x.id, ys.length ? ys.reduce((a, b) => a + b, 0) / ys.length : top0); });
  const aord = showA.slice().sort((p, q) => want.get(p.id) - want.get(q.id)); prev = -1e9; const aY = new Map(); aord.forEach((x) => { const y = Math.max(want.get(x.id), prev + 40); aY.set(x.id, y); prev = y; });
  const H = Math.max(top0 + showE.length * RH, prev + 30, (ty.length ? ty[ty.length - 1][1] : 0) + 30, 140), W = 1000, TX = 0, TW = 230, EX = 300, EW = 220, AX = 610, AW = 330;
  const cut = (s, n) => { s = String(s || ''); return s.length > n ? s.slice(0, n - 1) + '…' : s; }, nm = (id) => (E.get(id) ? E.get(id).canon : wnNm(id));
  const svg = h('svg', { viewBox: `0 0 ${W} ${H}`, role: 'group', 'aria-label': 'Connections: topics, names and claims', style: 'width:100%;min-width:720px;height:auto;display:block' });
  const claimLabel = (x) => `${nm(x.subj)} ${x.surface || x.pred} ${x.obj ? nm(x.obj) : (x.obj_text || '')}`.trim();
  const edgeEls = [], nodeEls = new Map(), meta = new Map(); let pinned = null;
  const addEdge = (d, style, ends, dash, w, op, arrow) => { const p = h('path', { d, fill: 'none', 'stroke-width': w, 'stroke-dasharray': dash || '', style: `stroke:${style};opacity:${op}` }); svg.append(p); edgeEls.push({ el: p, ends, op }); if (arrow) { const q = h('path', { d: arrow, style: `fill:${style};opacity:${op}` }); svg.append(q); edgeEls.push({ el: q, ends, op }); } };
  [['WHERE IT IS FILED (TOPIC TREE)', TX], ['WHO AND WHAT IS NAMED', EX], ['WHAT IS SAID ABOUT THEM', AX]].forEach(([t, x]) => svg.append(h('text', { x, y: 11, style: 'fill:var(--t3);font-size:10px;letter-spacing:.09em', text: t })));
  /* topic -> name links, styled by the evidence */
  showE.forEach((e) => { const t = topicOf(e), how = (e.iptc && e.iptc.how) || 'article-topic', S = WN_UP[how] || WN_UP['article-topic']; if (!t || !tY.has(t)) return; const y1 = tY.get(t), y2 = ey.get(e.id); addEdge(`M${TX + TW},${y1} C${TX + TW + 35},${y1} ${EX - 35},${y2} ${EX},${y2}`, 'var(--t2)', ['t:' + t, 'e:' + e.id], S[1], S[2], S[3]); });
  /* name -> claim links */
  showA.forEach((x) => { const y2 = aY.get(x.id); [[x.subj, ''], [x.obj, '5 3']].forEach(([id, dash]) => { if (id && eIds.has(id)) { const y1 = ey.get(id); addEdge(`M${EX + EW},${y1} C${EX + EW + 45},${y1} ${AX - 45},${y2} ${AX},${y2}`, 'var(--live)', ['e:' + id, 'a:' + x.id], dash, 1.7, 0.9); } }); });
  said.forEach((s) => { if (eIds.has(s.a) && aY.has(s.b)) { const y1 = ey.get(s.a), y2 = aY.get(s.b); addEdge(`M${EX + EW},${y1} C${EX + EW + 45},${y1} ${AX - 45},${y2} ${AX},${y2}`, 'var(--accent)', ['e:' + s.a, 'a:' + s.b], '1.5 3', 2.2, 0.95); } });
  /* claim -> claim arcs on the right: cause cues and same period */
  edges.filter((e) => (e.via === 'causal cue v0' || e.via === 'temporal') && aY.has(e.a) && aY.has(e.b)).slice(0, 8).forEach((e, i) => { const y1 = aY.get(e.a), y2 = aY.get(e.b), x0 = AX + AW, bx = x0 + 22 + (i % 3) * 8, cause = e.via === 'causal cue v0'; addEdge(`M${x0},${y1} C${bx + 12},${y1} ${bx + 12},${y2} ${x0},${y2}`, 'var(--warn)', ['a:' + e.a, 'a:' + e.b], cause ? '' : '4 3', 1.8, 0.95, cause ? `M${x0},${y2} l8,-4 l0,8 z` : null); });
  const setHi = (id) => { edgeEls.forEach((q) => { const on = id == null || q.ends.includes(id); q.el.style.opacity = on ? q.op : 0.07; }); const rel = new Set(id == null ? [] : [id]); if (id != null) edgeEls.forEach((q) => { if (q.ends.includes(id)) q.ends.forEach((i) => rel.add(i)); }); nodeEls.forEach((n, nid) => { n.style.opacity = id == null || rel.has(nid) ? 1 : 0.3; }); const d = document.getElementById('wn-cdet'); if (d) d.textContent = id == null ? 'Hover or focus a name, topic or claim to light up what it connects to. Click, or press Enter, to keep it selected.' : (meta.get(id) || ''); };
  const mkNode = (nid, x, y, w, hgt, rx, strokeStyle, label, children, desc) => { const gEl = h('g', { role: 'button', tabindex: '0', 'aria-label': label, style: 'cursor:pointer;outline:none', 'data-wn': 'cn-' + nid }, h('rect', { x, y, width: w, height: hgt, rx, style: `fill:var(--panel);${strokeStyle}` }), children); meta.set(nid, desc || label); nodeEls.set(nid, gEl);
    gEl.addEventListener('mouseenter', () => { if (pinned == null) setHi(nid); }); gEl.addEventListener('mouseleave', () => { if (pinned == null) setHi(null); });
    gEl.addEventListener('focus', () => { if (pinned == null) setHi(nid); gEl.firstChild.style.stroke = 'var(--accent)'; gEl.firstChild.style.strokeWidth = '2.5'; }); gEl.addEventListener('blur', () => { if (pinned == null) setHi(null); gEl.firstChild.style.stroke = ''; gEl.firstChild.style.strokeWidth = ''; });
    const toggle = () => { pinned = pinned === nid ? null : nid; setHi(pinned); }; gEl.addEventListener('click', toggle); gEl.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); toggle(); } else if (ev.key === 'Escape') { pinned = null; setHi(null); } });
    svg.append(gEl); return gEl; };
  ty.forEach(([t, y]) => { const n = nodes[t] || { label: wnNm(t), domain: '' }, ents = showE.filter((e) => topicOf(e) === t).map((e) => e.canon);
    mkNode('t:' + t, TX, y - 15, TW, 30, 8, 'stroke:var(--line);stroke-width:1', `Topic ${n.label}`, [h('text', { x: TX + 10, y: y - 2, style: 'fill:var(--t1);font-size:12px;font-weight:600', text: cut(n.label, 28) }), h('text', { x: TX + 10, y: y + 10, style: 'fill:var(--t3);font-size:10px', text: cut(n.domain, 34) })], `Topic: ${n.path || n.label}. Names filed under it here: ${ents.join(', ')}.`); });
  showE.forEach((e) => { const y = ey.get(e.id), how = (e.iptc && e.iptc.how) || '', ncl = showA.filter((x) => x.subj === e.id || x.obj === e.id).length + said.filter((s) => s.a === e.id).length;
    mkNode('e:' + e.id, EX, y - 10, EW, 20, 10, e.new ? 'stroke:var(--accent);stroke-width:1.6' : 'stroke:var(--line);stroke-width:1', `${e.canon}, ${WN_TYPE[e.type] || e.type}, ${e.new ? 'new' : 'already known'}`, [h('text', { x: EX + 12, y: y + 4, style: 'fill:var(--t1);font-size:12px', text: cut(e.canon, 22) }), h('text', { x: EX + EW - 10, y: y + 4, 'text-anchor': 'end', style: 'fill:var(--t3);font-size:10px', text: WN_TYPE[e.type] || e.type })],
      `${e.canon} (${WN_TYPE[e.type] || e.type}), ${e.new ? 'new in this window' : 'already known'}. Filed under ${pathOf(e) === '~' ? 'no topic' : pathOf(e).replace(/ > /g, ' › ')}${how ? ' by ' + ((WN_UP[how] || [how])[0]) : ''}. In ${ncl} claim link${ncl === 1 ? '' : 's'}.`); });
  showA.forEach((x) => { const y = aY.get(x.id), at = x.attrs || {}, chips = []; (at.amount || []).slice(0, 2).forEach((m) => chips.push(m.text)); (at.time || []).slice(0, 1).forEach((t) => chips.push(t.label || t.text)); if (at.place) chips.push('in ' + at.place); if (at.modality === 'predicted') chips.push('predicted');
    mkNode('a:' + x.id, AX, y - 17, AW, 34, 8, x.new ? 'stroke:var(--accent);stroke-width:1.6' : 'stroke:var(--line);stroke-width:1', claimLabel(x), [h('text', { x: AX + 10, y: y - 2, style: 'fill:var(--t1);font-size:12px', text: cut(claimLabel(x), 40) }), h('text', { x: AX + 10, y: y + 10, style: 'fill:var(--t3);font-size:10px', text: cut(chips.join(' · '), 44) }), h('text', { x: AX + AW - 8, y: y - 4, 'text-anchor': 'end', style: `fill:${x.new ? 'var(--accent)' : 'var(--live)'};font-size:10px;font-weight:600`, text: x.new ? 'new' : `reinforced ×${x.publishers || 2}` })],
      `Claim: ${claimLabel(x)}. ${x.new ? 'New in this window.' : 'Reinforced: other sources said it too.'}${chips.length ? ' ' + chips.join(', ') + '.' : ''}`); });
  const sw = (dash, w, col, op) => h('svg', { width: 30, height: 8, viewBox: '0 0 30 8', style: 'display:inline-block;vertical-align:middle;margin-right:5px' }, h('line', { x1: 0, y1: 4, x2: 30, y2: 4, 'stroke-width': w, 'stroke-dasharray': dash || '', style: `stroke:${col};opacity:${op}` }));
  const legFull = h('div', { style: 'display:flex;flex-direction:column;gap:4px;margin-top:6px' },
    h('div', { class: 'wn-leg' }, h('b', { text: 'A name is filed under a topic by:' }), Object.values(WN_UP).map((S) => h('span', null, sw(S[1], S[2], 'var(--t2)', S[3]), S[0]))),
    h('div', { class: 'wn-leg' }, h('b', { text: 'A name is linked to a claim as:' }), h('span', null, sw('', 1.7, 'var(--live)', 0.9), 'the subject'), h('span', null, sw('5 3', 1.7, 'var(--live)', 0.9), 'the object'), h('span', null, sw('1.5 3', 2.2, 'var(--accent)', 0.95), 'the speaker'), h('span', null, sw('', 1.8, 'var(--warn)', 0.95), 'amber arc: one claim causes another; dashed: same period')),
    h('div', { class: 'wn-leg' }, h('span', null, 'Topic nodes on the left come from the international news topic list (IPTC); names are people, places, organisations and ideas found in the text; claims are tidied statements about them.')));
  const leg = h('div', null, h('div', { class: 'wn-leg' }, h('span', null, h('i', { style: 'display:inline-block;width:14px;height:10px;border:1.6px solid var(--accent);border-radius:5px;margin-right:5px;vertical-align:middle' }), 'teal outline = new in this window'), h('span', null, h('i', { style: 'display:inline-block;width:14px;height:10px;border:1px solid var(--line);border-radius:5px;margin-right:5px;vertical-align:middle' }), 'grey = already known'), h('span', null, 'Hover or focus anything to light up its links.')), wnFold('ckey', 'How to read the lines', legFull));
  const hidden = (g.entities || []).length > showE.length || claims.length > showA.length, info = `${(g.entities || []).length} names and ${claims.length} claims found (${claims.filter((x) => x.new).length} claims new). Drawn: ${showE.length} best-connected names, ${showA.length} claims.`;
  const more = hidden || WN.cmore ? h('button', { class: 'tag', style: 'border:0;cursor:pointer;flex:none', 'data-wn': 'cmore', 'aria-pressed': WN.cmore ? 'true' : 'false', text: WN.cmore ? 'Show fewer' : 'Show more', onclick: () => { WN.cmore = !WN.cmore; WN.focusKey = 'cmore'; wnPaintPanel(); wnRestoreFocus(); } }) : null;
  setTimeout(() => setHi(null), 0);
  return [h('div', { style: 'display:flex;gap:10px;align-items:center;justify-content:space-between' }, h('div', { style: 'min-width:0', text: info }), more), leg, h('div', { id: 'wn-cdet', class: 'mt', role: 'status', 'aria-live': 'polite', style: 'min-height:30px;padding:5px 10px;border-left:3px solid var(--accent);background:var(--raised);border-radius:4px;color:var(--t1);font-size:13px', text: 'Hover or focus a name, topic or claim to light up what it connects to. Click, or press Enter, to keep it selected.' }), h('div', { style: 'overflow-x:auto;border:1px solid var(--line);border-radius:8px;padding:4px 8px' }, svg)];
}
async function wnKnow(key) { if (WN.kn[key]) return WN.kn[key]; const [k, d, cn, sn] = await Promise.all([wnApi('knowledge?src=' + encodeURIComponent(key)), wnApi('developments?src=' + encodeURIComponent(key)), wnApi('concepts?src=' + encodeURIComponent(key)).catch(() => null), fetch('./seen-concepts', { cache: 'no-store' }).then((r) => (r.ok ? r.json() : null)).catch(() => null)]); WN.kn[key] = { k: k.knowledge, d, art: k.articles || {}, cn, seen: sn }; return WN.kn[key]; }
/* T337: what each article added (new / reinforced / joined / kept apart, each with a short why) and the evidence trail per concept, rebuilt in the page from the stored knowledge and concepts feeds (same rules as the old knowledge-raw page, knTL). h() and textContent only. */
const wnNm1 = (x) => (x == null || x === '' ? '–' : String(x).replace(/^[a-z_]{2,12}:(?=\S)/, ''));
const wnTrip = (e) => [e.subject, e.predicate, e.object].map(wnNm1).join(' — ');
function wnTL(v) {
  if (v._tl) return v._tl;
  const K = v.k || {}, AR = v.art || {}, E = K.edges || {}, sq = (id) => { const a = AR[id]; return a && a.seq != null ? a.seq : -1; }, ev = {}, first = {}, add = (s, it) => { (ev[s] = ev[s] || []).push(it); };
  const tk = (t) => new Set(String(t || '').toLowerCase().replace(/[a-z_]{2,12}:/g, ' ').split(/[^a-z0-9]+/).filter((w) => w.length > 2).map((w) => w.slice(0, 5)));
  for (const id in E) {
    const e = E[id], all = e.fragments || [], fr = all.filter((f) => sq(f.art) >= 0).map((f) => ({ f, s: sq(f.art) })).sort((a, b) => a.s - b.s);
    if (!fr.length) continue;
    first[id] = fr[0].s; add(fr[0].s, { kind: 'new', id, frag: fr[0].f });
    const srcs = ((e.independent || {}).sources || []).map((s) => { const as = (s.arts || []).filter((a) => sq(a) >= 0).sort((a, b) => sq(a) - sq(b)); return { s, fa: as[0], fs: as.length ? sq(as[0]) : null }; }).filter((x) => x.fs != null).sort((a, b) => a.fs - b.fs);
    const artSrc = {}; srcs.forEach((x) => (x.s.arts || []).forEach((a) => { artSrc[a] = x; }));
    srcs.forEach((x, i) => { if (i > 0) add(x.fs, { kind: 'reinforced', id, was: i, now: i + 1, pub: x.s.pub, frag: all.find((f) => f.art === x.fa), prev: srcs.slice(0, i).map((y) => y.s.pub) }); });
    const sc = new Set(); for (const { f, s } of fr) { const x = artSrc[f.art]; if (x && f.art !== x.fa && !sc.has(f.art)) { sc.add(f.art); add(s, { kind: 'copy', id, pub: f.pub, of: x.s.pub, frag: f, base: all.find((g) => g.art === x.fa) }); } }
    const M = (e.slot || {}).members || [];
    if (M.length > 1) {
      const mt = M.map((m) => tk((m.predicate || '') + ' ' + (m.object || ''))), fm = {};
      for (const x of fr) { const ft = tk(x.f.sent); let bj = 0, bs = -1; mt.forEach((t, j) => { let n = 0; t.forEach((w) => { if (ft.has(w)) n++; }); const s2 = n / (t.size || 1); if (s2 > bs) { bs = s2; bj = j; } }); if (!(bj in fm)) fm[bj] = x; }
      const js = Object.keys(fm).map(Number).sort((a, b) => fm[a].s - fm[b].s || a - b); let A, B;
      if (js.length >= 2) { A = { m: M[js[0]], x: fm[js[0]] }; B = { m: M[js[1]], x: fm[js[1]] }; if (B.x.s < A.x.s) { const t = A; A = B; B = t; } }
      else { const f2 = fr.find((x) => x.f.art !== fr[0].f.art); if (f2) { A = { m: M[0], x: fr[0] }; B = { m: M[1], x: f2 }; } }
      if (A && B) add(Math.max(A.x.s, B.x.s), { kind: 'joined', id, A, B, prob: (e.slot || {}).min_pair_prob, how: (e.slot || {}).merged_how });
    }
  }
  for (const c of K.contested || []) { if (first[c.a] != null && first[c.b] != null) add(Math.max(first[c.a], first[c.b]), { kind: 'apart', id: c.a, c }); }
  return (v._tl = { ev, first });
}
const WN_KINDS = [['new', 'New facts'], ['reinforced', 'Reinforced'], ['joined', 'Joined'], ['apart', 'Kept apart'], ['copy', 'Copies ignored']];
function wnAddedCard(v, A) {
  const K = v.k || {}, AR = v.art || {}, E = K.edges || {}, a = A && AR[A.id], tr = (id) => (E[id] ? wnTrip(E[id]) : String(id)), titleOf = (id) => { const x = AR[id]; return x ? `${x.publisher || ''}: ${wnCut(x.title, 70)}` : ''; };
  if (!a) return wnCard('What this article added', h('div', { class: 'mt', text: 'This article is not part of the saved window, so there is no record of what it added.' }), 'grid-column:1/-1');
  const items = (wnTL(v).ev[a.seq] || []), open = new Set(), det = h('div', { id: 'wn-kdet', role: 'status', 'aria-live': 'polite', style: 'min-width:0;overflow:auto;max-height:300px;padding:6px 10px;border-left:3px solid var(--accent);background:var(--raised);border-radius:4px;font-size:12.5px' }), list = h('div', { style: 'min-width:0' });
  const frag = (f, lab) => h('div', { style: 'margin:6px 0' }, h('div', { class: 'mt', style: 'font-size:11px', text: `${lab ? lab + ' · ' : ''}${f ? (f.pub || '') + (AR[f.art] ? ' · ' + wnCut(AR[f.art].title, 70) : '') : 'no sentence recorded'}` }), f ? h('div', { style: 'color:var(--t1)', text: `“${f.sent}”` }) : null);
  const show = (head, why, rows) => { det.replaceChildren(h('div', { style: 'font-weight:600', text: head }), h('div', { class: 'mt', style: 'margin-top:2px', text: why }), ...[].concat(rows)); };
  const whyOf = (x) => ({ new: () => `First time this fact appears in the window; said by ${(x.frag && x.frag.pub) || 'one source'}.`, reinforced: () => `A new independent source (${x.pub}) said it; sources went from ${x.was} to ${x.now}.`, joined: () => `Two wordings counted as one fact (pair score ${x.prob == null ? '–' : (+x.prob).toFixed(2)}).`, apart: () => `Two sides kept separate: ${String(x.c.kind || 'contested').replace(/_/g, ' ')}${x.c.reversal ? ', a reversal' : ''}.`, copy: () => `Same wording as ${x.of}, so not counted as a second source.` }[x.kind])();
  const head = (x) => (x.kind === 'apart' ? `${tr(x.c.a)}  versus  ${tr(x.c.b)}` : tr(x.id));
  const detail = (x) => { const w = whyOf(x);
    if (x.kind === 'joined') show(head(x), w, [frag(x.A.x.f, 'wording A'), frag(x.B.x.f, 'wording B')]);
    else if (x.kind === 'apart') show(head(x), w + (x.c.note ? ' ' + x.c.note + '.' : ''), Object.values(x.c.sides || {}).map((s) => h('div', { style: 'margin:6px 0' }, h('div', { class: 'mt', style: 'font-size:11px', text: `${s.day || ''} · ${((s.speakers || [])[0] || {}).text || ''} said "${s.said || ''}"` }), h('div', { style: 'color:var(--t1)', text: `“${s.quote}”` }))));
    else if (x.kind === 'copy') show(head(x), w, [frag(x.frag, 'copy'), frag(x.base, 'original')]);
    else show(head(x), w, frag(x.frag, x.kind === 'new' ? 'first seen in' : 'new source')); };
  const draw = () => {
    const kids = [h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px' }, WN_KINDS.map(([k, nm]) => wnPill(`${nm} ${items.filter((x) => x.kind === k).length}`, k === 'new' ? 'good' : 'quiet')))];
    for (const [k, nm] of WN_KINDS) {
      const L = items.filter((x) => x.kind === k); if (!L.length) continue; const cap = open.has(k) ? L.length : 6;
      kids.push(h('div', { class: 'mt', style: 'margin:8px 0 3px;font-weight:600;color:var(--t1)', text: `${nm} (${L.length})` }));
      L.slice(0, cap).forEach((x) => kids.push(h('button', { class: 'tag', style: 'display:block;width:100%;text-align:left;border:0;cursor:pointer;margin:2px 0;white-space:normal', 'data-wn': 'kd-' + k + '-' + x.id, 'data-kind': k, onclick: () => detail(x) }, h('span', { style: 'color:var(--t1)', text: wnCut(head(x), 90) }), h('span', { class: 'mt', style: 'display:block;font-size:11px', text: whyOf(x) }))));
      if (L.length > cap) kids.push(h('button', { class: 'tag', style: 'border:0;cursor:pointer', onclick: () => { open.add(k); draw(); }, text: `Show all ${L.length}` }));
    }
    if (!items.length) kids.push(h('div', { class: 'mt', text: 'Nothing new here: every sentence repeated what was already known.' }));
    list.replaceChildren(...kids);
  };
  draw();
  /* evidence trail: one click on a concept shows its source sentences and their articles */
  const cs = ((v.cn || {}).concepts || []), byId = new Map();
  cs.forEach((c) => { const fr = []; (c.edge_ids || []).forEach((id) => ((E[id] || {}).fragments || []).forEach((f) => fr.push({ f, id }))); byId.set(c.id, { c, fr, mine: fr.filter((x) => x.f.art === A.id) }); });
  const mineC = [...byId.values()].filter((x) => x.mine.length).sort((p, q) => q.mine.length - p.mine.length);
  const cbtn = mineC.slice(0, 14).map((x) => h('button', { class: 'tag', style: 'border:0;cursor:pointer', 'data-wn': 'kc-' + x.c.id, onclick: () => { const seen = new Set(), rows = [...x.mine, ...x.fr.filter((y) => y.f.art !== A.id)].filter((y) => { const q = y.f.art + '|' + y.f.sent; if (seen.has(q)) return false; seen.add(q); return true; });
    show(`${x.c.label} (${x.c.kind || ''})`, `${x.fr.length} source sentences in ${new Set(x.fr.map((y) => y.f.art)).size} articles; ${x.mine.length} from this article. Showing the first ${Math.min(8, rows.length)}, this article first.`, rows.slice(0, 8).map((y) => frag(y.f, x.mine.includes(y) ? 'this article' : ''))); }, text: `${x.c.label} · ${x.mine.length}` }));
  return h('div', { class: 'card', id: 'wn-kadd', 'data-article': A.id, style: 'padding:10px 12px;grid-column:1/-1;min-width:0' },
    h('div', { class: 'mt', style: 'text-transform:uppercase;letter-spacing:.06em;font-size:11px', text: `What this article added (article ${a.seq + 1} of ${(K.growth || []).length})` }), h('div', { style: 'font-size:12.5px;margin:2px 0 6px', text: titleOf(A.id) }),
    h('div', { style: 'display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:10px' }, list, h('div', { style: 'min-width:0' }, h('div', { class: 'mt', style: 'font-size:11px;margin-bottom:4px', text: 'Click a fact below, or a concept here, to read its source sentences.' }), cbtn.length ? h('div', { style: 'display:flex;gap:5px;flex-wrap:wrap;margin-bottom:8px' }, cbtn) : h('div', { class: 'mt', text: 'No concepts feed for this window.' }), det)));
}

/* T335: concept map and concept cards on the Knowledge stage, from the stored concepts, knowledge and developments feeds. One tile per stored concept (size = facts, colour = the feed's state field); one click opens the card in the same area (what it did, who opposes it, source articles, then the levels domain > area > concept > development > claim > fragment as far as the data goes). 'New since your mark': this page has no reader mark, so it lists concepts first seen in the latest article. h() and textContent only. */
const WN_STATE = { settled: ['--good', 'seen by 3 or more owners, nothing new in the last day'], emerging: ['--accent', 'new or thinly supported'], active: ['--live', 'still changing'], contested: ['--warn', 'sources disagree'], gap: ['--mut', 'a part of the card cannot be filled yet'] };
/* T344: name and source of the 20 resource: concepts, built by integration-2026-12-05/scripts/t344-resource-cards/build.py from resources.csv and the slow_consolidate store (consolidated.json, ticks.jsonl). */
const WN_RES = {"resource:asset_wealth":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":18,"group":"financial","name":"Wealth and assets","publishers":["BBC Business","BBC UK","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times"],"ticks":[4,5,6,8,10,11,12,13,14,17,20,22,23,24,25,27,28,30]},"resource:atmosphere_climate":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"natural","name":"Air and climate","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:built_infrastructure":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":4,"fragments":13,"group":"produced","name":"Built infrastructure","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30,36,40]},"resource:computing_capacity":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"produced","name":"Computing and networks","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:food_stock":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":33,"group":"natural","name":"Food supply","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","CNBC Top","France 24","Guardian Business","Japan Times","Straits Times","The Hindu"],"ticks":[1,2,3,4,6,7,9,10,12,15,16,17,18,19,21,22,23,24,25,26,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:housing_stock":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"produced","name":"Housing stock","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:labour_force":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"human","name":"Labour","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:land_soil":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"natural","name":"Land and soil","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:legitimacy":{"days":["2026-11-18","2026-11-19"],"edges":2,"fragments":7,"group":"institutional","name":"Legitimacy","publishers":["Boston Globe","CNBC Top","Daily Maverick","France 24","Japan Times","NPR News","Straits Times"],"ticks":[5,8,11,13,14,20,27]},"resource:minerals_materials":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":40,"group":"natural","name":"Minerals and materials","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times","The Hindu"],"ticks":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:monetary_credit":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"financial","name":"Money and credit","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:population":{"days":["2026-11-18","2026-11-19"],"edges":2,"fragments":7,"group":"human","name":"Population","publishers":["Boston Globe","CNBC Top","Daily Maverick","France 24","Japan Times","NPR News","Straits Times"],"ticks":[5,8,11,13,14,20,27]},"resource:population_health":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"human","name":"Population health","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]},"resource:primary_energy":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":40,"group":"natural","name":"Energy sources (fuels, sun, wind, water)","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times","The Hindu"],"ticks":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:productive_capital":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":18,"group":"produced","name":"Productive capital","publishers":["BBC Business","BBC UK","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times"],"ticks":[4,5,6,8,10,11,12,13,14,17,20,22,23,24,25,27,28,30]},"resource:public_finances":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":40,"group":"financial","name":"Public finances","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times","The Hindu"],"ticks":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:social_trust":{"days":["2026-11-18","2026-11-19"],"edges":2,"fragments":7,"group":"social","name":"Social trust and cohesion","publishers":["Boston Globe","CNBC Top","Daily Maverick","France 24","Japan Times","NPR News","Straits Times"],"ticks":[5,8,11,13,14,20,27]},"resource:state_capacity":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":40,"group":"institutional","name":"State capacity and public safety","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times","The Hindu"],"ticks":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:supply_networks":{"days":["2026-11-18","2026-11-19","2026-11-20","2026-11-21"],"edges":5,"fragments":40,"group":"produced","name":"Trade and supply links","publishers":["Al Jazeera","BBC Business","BBC UK","BBC World","Boston Globe","CNBC Top","Daily Maverick","France 24","Guardian Business","Japan Times","NPR News","Straits Times","The Hindu"],"ticks":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]},"resource:water":{"days":["2026-11-18","2026-11-19"],"edges":4,"fragments":11,"group":"natural","name":"Freshwater","publishers":["BBC Business","BBC UK","France 24","Guardian Business","Japan Times","Straits Times"],"ticks":[4,6,10,12,17,22,23,24,25,28,30]}};
function wnMarkGet(src) { try { return (JSON.parse(localStorage.getItem('wns.mark.v1')) || {}).sources?.[src] || null; } catch (e) { return null; } }
function wnMarkSet(src, m) { try { let o; try { o = JSON.parse(localStorage.getItem('wns.mark.v1')); } catch (e) { o = null; } if (!o || !o.sources) o = { v: 1, sources: {} }; o.sources[src] = m; localStorage.setItem('wns.mark.v1', JSON.stringify(o)); } catch (e) { /* full or blocked store: page keeps working */ } }
function wnConceptCard(v) {
  const K = v.k || {}, AR = v.art || {}, E = K.edges || {}, cs = ((v.cn || {}).concepts || []), devs = ((v.d || {}).developments || []);
  if (!cs.length) return wnCard('Concept map', h('div', { class: 'mt', text: 'There is no concepts feed for this window, so there is no map.' }), 'grid-column:1/-1');
  const area = (WN_SRC.find((s) => s[0] === WN.src) || [0, (v.cn.source || {}).area_label || WN.src])[1], last = (K.growth || []).length - 1, byId = new Map(cs.map((c) => [c.id, c]));
  const stc = (s) => `var(${(WN_STATE[s] || ['--mut'])[0]})`, trip = (e) => wnTrip(e);
  const arts = (c) => { const m = new Map(); (c.edge_ids || []).forEach((id) => ((E[id] || {}).fragments || []).forEach((f) => { if (!m.has(f.art)) m.set(f.art, f); })); return m; };
  const subj = {}; Object.keys(E).forEach((id) => { (subj[E[id].subject] = subj[E[id].subject] || []).push(id); });
  const det = h('div', { id: 'wn-cdet', role: 'status', 'aria-live': 'polite', style: 'min-width:0;overflow:auto;max-height:430px;padding:8px 12px;border-left:3px solid var(--accent);background:var(--raised);border-radius:4px;font-size:12.5px' }, h('div', { class: 'mt', text: 'Click a concept on the map to read its card here.' }));
  const sec = (t, ...kids) => h('div', { style: 'margin:8px 0 0' }, h('div', { class: 'mt', style: 'font-size:11px;text-transform:uppercase;letter-spacing:.06em', text: t }), ...kids);
  const line = (t, c) => h('div', { style: `margin:2px 0;${c || ''}`, text: t });
  const none = (t) => h('div', { class: 'mt', style: 'margin:2px 0;font-style:italic', text: t });
  const tiles = new Map();
  const open = (c) => {
    tiles.forEach((b, id) => { b.style.outline = id === c.id ? '2px solid var(--t1)' : 'none'; });
    const cd = c.card || {}, RC = WN_RES[c.id], A = arts(c), did = cd.did || [], subs = (subj[c.id] || []).map((i) => E[i]);
    const dids = did.length ? did.slice(0, 4).map((x) => line(`${x.verb} ${(x.objects || []).join(', ')}${x.days ? ', ' + x.days : ''} · ${x.outlets} outlet${x.outlets === 1 ? '' : 's'}`))
      : (subs.length ? [h('div', { class: 'mt', text: 'No action verb was read; facts where it is the subject:' }), ...subs.slice(0, 3).map((e) => line(trip(e)))] : [none(did ? 'No action was read with this concept as the subject (the data holds an empty list).' : 'not in the data')]);
    const op = cd.opponents, opp = op === undefined ? [none('not in the data')] : (op.length ? op.slice(0, 6).map((x) => line(`${x.label || x.concept} · ${x.n} fact${x.n === 1 ? '' : 's'}`)) : [none('none recorded (the data holds an explicit empty opposes list)')]);
    const srcL = [...A.entries()].slice(0, 6).map(([id, f]) => line(`${f.pub || ''} · ${wnCut((AR[id] || {}).title || '', 80)}`)), srcs = srcL.length ? [...srcL, A.size > 6 ? none(`+ ${A.size - 6} more articles`) : null] : RC ? [line(`Consolidation store (slow_consolidate run for ${area}): ${RC.edges} stored entries built from ${RC.fragments} tick-log lines, ticks ${RC.ticks[0]} to ${RC.ticks[RC.ticks.length - 1]}, days ${RC.days.join(', ')}; ${RC.publishers.length} publishers: ${RC.publishers.slice(0, 4).join(', ')}${RC.publishers.length > 4 ? ' and ' + (RC.publishers.length - 4) + ' more' : ''}.`), none('This is the consolidation store, not news articles: its item ids are not in this window\'s knowledge feed, so no article title can be shown.')] : [none('not in the data: this concept has no fact in the saved knowledge feed')];
    const dv = devs.filter((x) => (x.members || []).some((m) => A.has(m.id)));
    const cl = (c.edge_ids || []).map((i) => [i, E[i]]).filter((x) => x[1]).slice(0, 5);
    const lv = (n, t, kids, ind) => h('div', { style: `margin:3px 0 3px ${ind * 12}px;padding-left:8px;border-left:2px solid var(--line, #888)` }, h('div', { style: 'font-weight:600', text: `${n} · ${t}` }), ...[].concat(kids));
    det.replaceChildren(
      h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap;align-items:center' }, h('b', { style: 'font-size:14px', text: c.label || c.id }), wnPill(c.kind || 'concept', 'quiet'), h('span', { class: 'pill', style: `background:${stc(c.state)};color:#000`, text: c.state || 'state not known' }), h('span', { class: 'mt', text: `${c.facts} facts · ${c.owners} owner${c.owners === 1 ? '' : 's'} · certainty ${c.certainty}` })),
      ...(RC ? [sec('Name', line(`${RC.name} (${RC.group} resource; name from resources.csv)`))] : []),
      sec('What it did', ...dids), sec('Who opposes it', ...opp), sec('Source articles', ...srcs),
      sec('Go deeper (all levels, from the data)',
        lv('Domain', 'not in the data (concepts carry no domain field)', [], 0), lv('Area', area, [], 1), lv('Concept', c.label || c.id, [], 2),
        lv('Development', dv.length ? `${dv.length} of ${devs.length}` : 'none: this concept\'s articles sit in no named development', dv.slice(0, 3).map((x) => line(`${wnCut(x.title, 70)} · ${x.certainty_word || ''} · ${x.articles} articles`)), 3),
        lv('Claim', cl.length ? `${cl.length} shown of ${(c.edge_ids || []).filter((i) => E[i]).length}` : 'not in the data', cl.map(([i, e]) => line(trip(e))), 4),
        lv('Fragment', cl.length ? 'the sentence behind each claim' : 'not in the data', cl.map(([i, e]) => { const f = (e.fragments || [])[0]; return f ? line(`“${wnCut(f.sent, 160)}” (${f.pub || ''})`, 'color:var(--t1)') : none('no sentence recorded'); }), 5)));
  };
  const cnt = {}; cs.forEach((c) => { cnt[c.state] = (cnt[c.state] || 0) + 1; });
  const sorted = cs.slice().sort((a, b) => (b.facts - a.facts) || String(a.label).localeCompare(String(b.label)));
  const map = h('div', { id: 'wn-cmap', style: 'display:flex;flex-wrap:wrap;gap:4px;align-items:flex-start;align-content:flex-start;max-height:430px;overflow:auto' }, sorted.map((c) => { const s = Math.round(34 + 4.5 * Math.sqrt(c.facts || 0)), b = h('button', { class: 'tag', 'data-wn': 'cm-' + c.id, 'data-state': c.state, title: `${c.label} · ${c.kind} · ${c.state} · ${c.facts} facts`, style: `width:${s}px;height:${s}px;padding:2px;border:0;cursor:pointer;overflow:hidden;font-size:${s > 60 ? 11 : 9}px;line-height:1.15;text-align:left;white-space:normal;word-break:break-word;color:var(--t1);background:color-mix(in srgb, ${stc(c.state)} 32%, var(--raised));border-left:4px solid ${stc(c.state)}`, onclick: () => open(c), text: wnCut(c.label, s > 60 ? 28 : 14) }); tiles.set(c.id, b); return b; }));
  const mark = wnMarkGet(WN.src), seenIds = mark ? new Set(mark.ids) : null, fresh = seenIds ? cs.filter((c) => !seenIds.has(c.id)) : cs.filter((c) => c.first_seq === last), freshB = fresh.map((c) => h('button', { class: 'tag', style: 'border:0;cursor:pointer', 'data-wn': 'cn-' + c.id, title: (v.seen && v.seen.concepts[c.id]) ? `first seen ${v.seen.concepts[c.id].first_seen_day}, in ${v.seen.concepts[c.id].windows_seen.length} window(s), ${v.seen.concepts[c.id].publishers.length} publisher(s)` : 'not in the seen-concepts file', onclick: () => open(c), text: c.label }));
  return h('div', { class: 'card', id: 'wn-cmapcard', style: 'padding:10px 12px;grid-column:1/-1;min-width:0' },
    h('div', { class: 'mt', style: 'text-transform:uppercase;letter-spacing:.06em;font-size:11px', text: `Concept map: ${cs.length} concepts in ${area}` }),
    h('div', { class: 'mt', style: 'font-size:11px;margin:2px 0 6px', text: 'One tile per stored concept. Size = number of facts. Colour = the concept\'s state field. Click a tile to open its card on the right.' }),
    h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px' }, Object.keys(WN_STATE).filter((s) => cnt[s]).map((s) => h('span', { class: 'pill', title: WN_STATE[s][1], style: `background:color-mix(in srgb, ${stc(s)} 45%, var(--raised));border-left:4px solid ${stc(s)}`, text: `${s} ${cnt[s]}` }))),
    h('div', { style: 'display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px' }, map, det),
    h('div', { style: 'margin-top:8px' }, h('div', { class: 'mt', style: 'font-size:11px;text-transform:uppercase;letter-spacing:.06em', text: `New since your mark (${fresh.length})` }), h('button', { class: 'tag', 'data-wn': 'mark-now', style: 'border:0;cursor:pointer', onclick: () => { wnMarkSet(WN.src, { saved: new Date().toISOString(), window: (v.cn.source || {}).name || WN.src, ids: cs.map((c) => c.id) }); const old = document.getElementById('wn-cmapcard'); if (old) old.replaceWith(wnConceptCard(v)); }, text: 'Mark now' }), h('div', { class: 'mt', style: 'font-size:11px;margin:2px 0 4px', text: mark ? `Your mark was saved ${mark.saved.slice(0, 10)} on window ${mark.window}; this lists the ${fresh.length} of ${cs.length} concepts now in the map that were not in it. ${fresh.filter((c) => v.seen && v.seen.concepts[c.id] && v.seen.concepts[c.id].first_seen_day > mark.saved.slice(0, 10)).length} of them were first published after the mark day.` : `This page has no reader mark yet, so this lists concepts first seen in the latest article (article ${last + 1} of ${last + 1}).` }), fresh.length ? h('div', { style: 'display:flex;gap:5px;flex-wrap:wrap' }, freshB) : h('div', { class: 'mt', text: mark ? 'None: every concept now in the map was in your mark.' : 'None: the latest article added no new concept.' })));
}
function wnPKnowledge(A) {
  if (WN.src === 'queue') return [h('div', { class: 'card', style: 'padding:10px 12px', text: 'Knowledge is built over a finished window of stories, so it is not available for live queue articles. This is itself a finding: live news reaches Connect, and Knowledge only forms after a window is consolidated.' })];
  const key = WN.src, box = h('div', { id: 'wn-kn', role: 'presentation' }, h('div', { class: 'wn-sk' }, [60, 90, 75].map((w) => h('i', { style: `width:${w}%` }))));
  wnKnow(key).then((v) => { const n = document.getElementById('wn-kn'); if (n && WN.stage === 'knowledge' && WN.src === key) n.replaceWith(wnKnBody(v, WN.A || A)); }).catch((e) => { const n = document.getElementById('wn-kn'); if (n) n.textContent = `Knowledge did not load: ${e.message}`; });
  return [box];
}
function wnKnBody(v, A) {
  const { k, d } = v;
  const f = k.funnel || {}, c = k.counters || {}, gr = k.growth || [], devs = d.developments || [];
  const W = 300, H = 70, mx = Math.max(1, ...gr.map((g) => g.assertions)), xx = (i) => 6 + ((W - 12) * i) / Math.max(1, gr.length - 1), yy = (v) => H - 6 - ((H - 12) * v) / mx;
  const spark = h('svg', { viewBox: `0 0 ${W} ${H}`, style: 'width:100%;max-width:340px;height:auto', role: 'img', 'aria-label': 'assertions known after each article' }, h('polyline', { fill: 'none', style: 'stroke:var(--live)', 'stroke-width': 2, points: gr.map((g, i) => `${xx(i).toFixed(1)},${yy(g.assertions).toFixed(1)}`).join(' ') }), h('polyline', { fill: 'none', style: 'stroke:var(--warn)', 'stroke-width': 2, points: gr.map((g, i) => `${xx(i).toFixed(1)},${yy(g.reinforced * 4).toFixed(1)}`).join(' ') }));
  const mine = devs.find((x) => JSON.stringify(x.members || []).includes((A && A.id) || '#none'));
  const big = (t) => h('b', { class: 'num', style: 'font-size:20px;line-height:1.1', text: String(t) }), nb = (lab, val, sub) => h('div', { class: 'card', style: 'padding:7px 10px' }, h('div', { class: 'mt', style: 'font-size:11px;text-transform:uppercase;letter-spacing:.06em', text: lab }), big(val), h('div', { class: 'mt', style: 'font-size:11px', text: sub }));
  const shown = devs.slice(0, 4);
  return h('div', { id: 'wn-kn', style: 'display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px' },
    h('div', { style: 'display:flex;flex-direction:column;gap:8px;min-width:0' }, h('div', { style: 'display:grid;grid-template-columns:1fr 1fr;gap:8px' }, nb('Articles read', f.observations, `${k.publishers} publishers · ${k.as_of}`), nb('Assertions known', f.assertions, `${f.concepts} concepts`), nb('Reinforced', c.reinforced && c.reinforced.n, 'said by another source'), nb('Contested', c.contested && c.contested.n, `sources disagree; ${(c.bridging && c.bridging.n) || 0} bridge stories`)),
      wnCard('How it grew', [spark, h('div', { class: 'mt', style: 'font-size:11px', text: `Blue: assertions after each of ${gr.length} articles. Amber: reinforced (x4). PROVISIONAL.` })])),
    h('div', { style: 'display:flex;flex-direction:column;gap:8px;min-width:0' }, k.answer && (k.answer.statements || []).length ? wnCard('Sourced answer', h('div', { style: 'font-size:13px', text: wnCut(String(k.answer.statements[0].text).split(' [')[0], 150) })) : null,
      h('div', { style: 'font-weight:600;font-size:13px', text: mine ? `This article belongs to: "${wnCut(mine.title, 70)}"` : 'This article is not in a named development (thin, or a copy).' }),
      h('table', { class: 'tt' }, h('tr', null, ['Development (what happened next)', 'Certainty', 'Articles'].map((t) => h('th', { text: t }))), shown.map((x) => h('tr', { style: x === mine ? 'font-weight:600' : '' }, h('td', { text: wnCut(x.title, 56) }), h('td', { text: x.certainty_word || '' }), h('td', { text: String(x.articles) })))), devs.length > shown.length ? h('div', { class: 'mt', text: `+ ${devs.length - shown.length} more developments` }) : null),
    wnConceptCard(v), wnAddedCard(v, A));
}
function wnPWorld(A) {
  const w = A.world || {}, res = w.resources || [], ev = new Map((w.events || []).map((e) => [e.name, e])), dir = (s) => (s > 0 ? 'up' : (s < 0 ? 'down' : 'no direction'));
  const tiles = res.map((r) => { const e = ev.get(r.name); return h('div', { class: 'card', title: `${r.group}: ${r.name}`, style: `padding:5px 8px;${e ? 'border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset' : 'opacity:.6'}` }, h('b', { style: 'font-size:12px;display:block;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis', text: r.name }), h('div', { class: 'mt', style: 'font-size:11px', text: e ? `touched · ${dir(e.signed)}` : (r.state || '–') })); });
  return [h('div', { style: 'font-size:13px', text: w.counted ? `${ev.size} of ${res.length} world resources touched by this article (outlined). Landing decision: ${String(w.decision || 'none').startsWith('ANSWER') ? 'answered (provisional)' : 'not answered'}. Unoutlined tiles show how the resource moves across the window; most moves have no direction yet.` : 'This article is counted once and moves nothing (a copy, or a story already counted).' }), wnGrid(tiles, 150)];
}
function wnPDecision(A) {
  const g = A.g4 || {}, asr = (g.assertions || []).filter((x) => x.kind === 'claim'), nw = asr.filter((x) => x.new).length, w = A.world || {}, d = A.decider || {};
  const ans = Object.entries(d).filter(([, v]) => String(v.outcome).startsWith('ANSWER')).map(([f]) => f), held = Object.entries(d).filter(([, v]) => !String(v.outcome).startsWith('ANSWER')).map(([f]) => f);
  const U = (A.units || []).filter((u) => u.sent_text && u.merge && (!u.filter || u.filter.kept)), best = U.find((u) => u.merge.result === '+EVIDENCE') || U[0], c = A.codes || {};
  const nope = (A.stages || []).filter((s) => s.state === 'not_attached' || s.state === 'deferred').map((s) => s.name);
  return [wnGrid([
    wnCard('What changed', [h('b', { text: `${nw} new · ${asr.length - nw} reinforced assertions` }), h('div', { class: 'mt', text: `${(g.entities || []).filter((e) => e.new).length} new entities; ${w.counted ? (w.events || []).length + ' world resources moved' : 'no world resources moved'}` })]),
    wnCard('How sure', [h('div', { style: 'display:flex;gap:6px;flex-wrap:wrap' }, ans.map((f) => wnPill(`${wnField(f)}: answered`, 'good')), held.map((f) => wnPill(`${wnField(f)}: not answered`, 'quiet'))), h('div', { class: 'mt', style: 'margin-top:6px', text: `Topic: ${c.node_label || c.l2_label || 'none'}, confidence ${wnF2((A.p || {}).rerank_p)}.` })]),
    wnCard('Evidence', best ? [h('div', { style: 'font-size:13px', text: `"${wnCut(best.sent_text, 150)}"` }), h('div', { class: 'mt', text: `${A.publisher} | ${A.title}` })] : h('div', { class: 'mt', text: 'No evidence sentence for this article.' }))], 240),
    wnCard('What to do with it', [h('div', { text: ans.length ? `Use, as provisional: ${ans.map((f) => wnField(f)).join(', ')}.` : 'Nothing is answered for this article.' }), held.length ? h('div', { text: `Do not use (not answered): ${held.map((f) => wnField(f)).join(', ')}.` }) : null, (A.gaps || []).length ? h('div', { class: 'mt', style: 'margin-top:6px', text: 'Still unknown: ' + A.gaps.slice(0, 3).map((x) => wnGapText(x)).join('; ') + (A.gaps.length > 3 ? `; and ${A.gaps.length - 3} more (see the column on the right)` : '') + '.' }) : null, nope.length ? h('div', { class: 'mt', text: `Not run in the fast chain: ${nope.join(', ')}.` }) : null])];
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
function wnHelp(W) {
  const n = WNS.n, a = WNS.answered || {}, B = (W && W.budget) || { p50: 300, p90: 600 }, opp = wnOppList()[0], slow = W && (W.p50 > B.p50 || W.p90 > B.p90);
  const flow = []; WN_ST.forEach((s, i) => { if (i) flow.push(h('i', { text: '→' })); flow.push(h('span', { class: 'tag', text: `${i + 1} ${s[1]}` })); });
  const stat = (label, val, tone) => h('span', { class: 'wn-stat' }, h('span', { class: 'mt', text: label }), ' ', h('b', { class: tone ? `t-${tone}` : '', style: tone ? 'color:var(--c)' : '', text: val }));
  return h('div', { class: 'wn-help' },
    h('span', { class: 'wn-help-t' }, 'New here? A machine reads the news in seven steps and ends with a decision.'),
    h('button', { class: 'tag', style: 'border:0;cursor:pointer', popovertarget: 'wn-howto', text: 'What is this page?' }), h('button', { class: 'tag', style: 'border:0;cursor:pointer', popovertarget: 'wn-gloss', text: 'Glossary' }),
    h('span', { style: 'flex:1' }),
    W ? stat('Typical story', `${Math.round(W.p50)} ms (target ${B.p50})`, slow ? 'warn' : 'good') : null, n ? stat('Topic answered', `${a.topic} of ${n}`, 'warn') : null,
    h('div', { id: 'wn-howto', class: 'wn-gloss', popover: '' }, h('h3', { text: 'A machine that reads the news and tells you what to do about it' }),
      h('p', { style: 'color:var(--t2);text-wrap:pretty', text: 'Every day thousands of news articles arrive. The knowledge pipeline reads each one, picks out the facts, links them to what is already known, and ends with a decision a person can act on. It works in seven steps:' }), h('div', { class: 'wn-flow' }, flow),
      h('p', { style: 'color:var(--t2);text-wrap:pretty', text: 'Pick a story, press Next article, then click through the seven steps, or use the left and right arrow keys. The column on the right of each step explains the step and shows how it does across the 65 most recent stories, with what to improve.' }),
      h('button', { class: 'tag', style: 'border:0;cursor:pointer;margin-top:8px', popovertarget: 'wn-howto', popovertargetaction: 'hide', text: 'Close' })),
    h('div', { id: 'wn-gloss', class: 'wn-gloss', popover: '' }, h('h3', { text: 'Glossary' }), h('dl', { style: 'margin:0' }, WN_GLOSS.map(([k, v]) => [h('dt', { text: k }), h('dd', { text: v })])), h('button', { class: 'tag', style: 'border:0;cursor:pointer;margin-top:12px', popovertarget: 'wn-gloss', popovertargetaction: 'hide', text: 'Close' })));
}
function wnScrollParent(el) { for (let p = el.parentElement; p; p = p.parentElement) { const o = getComputedStyle(p).overflowY; if ((o === 'auto' || o === 'scroll') && p.scrollHeight > p.clientHeight + 1) return p; } return document.scrollingElement; }
/* size the walkthrough to the screen: the tabs and the whole panel fit without page scrolling (a floor of 400 px; the zones scroll inside if a step is taller) */
function wnFit() {
  const r = WN.root; if (!r || !r.isConnected) return; const card = r.querySelector('.wn'), panel = r.querySelector('.wn-panel'); if (!card || !panel) return;
  if (card.clientWidth <= 820) { panel.style.removeProperty('height'); return; }
  const sc = wnScrollParent(r), page = sc === document.scrollingElement, viewH = page ? innerHeight : sc.clientHeight, scTop = page ? 0 : sc.getBoundingClientRect().top, off = card.getBoundingClientRect().top - scTop + (page ? scrollY : sc.scrollTop);
  const chrome = card.getBoundingClientRect().height - panel.getBoundingClientRect().height;
  panel.style.height = `${Math.max(400, Math.floor(viewH - off - chrome - 16))}px`;
}
function wnRestoreFocus() { if (!WN.inside || !WN.root) return; const k = WN.focusKey, el = k ? WN.root.querySelector(`[data-wn="${k}"]`) : null; if (el && document.activeElement !== el) el.focus({ preventScroll: true }); }
function wnRestore() { const out = WN.root && WN.root.querySelector('.wn-out'), ev = WN.root && WN.root.querySelector('.wn-ev'); if (out) out.scrollTop = WN.scroll.out; if (ev) ev.scrollTop = WN.scroll.ev; wnRestoreFocus(); }
function wnMount(steps) {
  WN.steps = steps;
  if (WN.root) { wnPaintStrip(); const ev = WN.root.querySelector('.wn-ev'); if (ev) { const t = ev.scrollTop; ev.replaceChildren(...wnEvidence(WN.stage)); ev.scrollTop = t; } requestAnimationFrame(() => { wnRestore(); wnFit(); }); return WN.root; }
  if (!document.getElementById('wn-css')) document.head.append(h('style', { id: 'wn-css', text: WN_CSS }));
  const tabs = WN_ST.map(([id, name], i) => h('button', { role: 'tab', id: 'wn-tab-' + id, 'data-stage': id, 'data-wn': 'tab-' + id, 'aria-controls': 'wn-panel', 'aria-selected': 'false', tabindex: '-1', class: 'wn-tab', onclick: () => { WN.focusKey = 'tab-' + id; wnSelect(id); } }, h('span', { class: 'nm' }, h('span', { text: `${i + 1} ${name}` }), h('span', { class: 'pc', text: '' })), h('span', { class: 'st', text: '' }), h('span', { class: 'seg' }, h('i', { style: 'width:0;background:var(--accent)' }))));
  const strip = h('div', { id: 'wn-strip', class: 'wn-strip', role: 'tablist', 'aria-label': 'The seven pipeline steps' }, tabs);
  strip.addEventListener('keydown', (e) => { const i = WN_ST.findIndex((s) => s[0] === WN.stage); let j = null; if (e.key === 'ArrowRight') j = (i + 1) % WN_ST.length; else if (e.key === 'ArrowLeft') j = (i + WN_ST.length - 1) % WN_ST.length; else if (e.key === 'Home') j = 0; else if (e.key === 'End') j = WN_ST.length - 1; if (j == null) return; e.preventDefault(); WN.focusKey = 'tab-' + WN_ST[j][0]; wnSelect(WN_ST[j][0], true); });
  const src = h('div', { id: 'wn-src', class: 'chips', style: 'margin:0', role: 'group', 'aria-label': 'Story source' }, WN_SRC.map(([k, t]) => h('button', { class: 'tag', 'data-src': k, 'data-wn': 'src-' + k, 'aria-pressed': 'false', text: t, onclick: () => { WN.focusKey = 'src-' + k; wnPick(k); } })));
  const next = h('button', { id: 'wn-next', class: 'tag on wn-next', 'data-wn': 'next', 'aria-disabled': 'false', text: 'Next article', onclick: () => { WN.focusKey = 'next'; if (!WN.busy) wnRead(false); } });
  const ph = h('div', { class: 'wn-ph' }, h('div', { id: 'wn-ph-t', class: 'wn-ph-t' }), h('button', { id: 'wn-ns', class: 'tag wn-ns', 'data-wn': 'nextstage', text: '', onclick: () => { const i = WN_ST.findIndex((s) => s[0] === WN.stage); if (WN_ST[i + 1]) { WN.focusKey = 'nextstage'; wnSelect(WN_ST[i + 1][0]); } } }));
  const panel = h('div', { id: 'wn-panel', class: 'wn-panel', role: 'tabpanel', tabindex: '-1', 'aria-labelledby': 'wn-tab-read' }, h('div', { class: 'wn-out' }), h('aside', { class: 'wn-ev', 'aria-label': 'This step across recent stories' }));
  panel.querySelector('.wn-out').addEventListener('scroll', (e) => { WN.scroll.out = e.target.scrollTop; }); panel.querySelector('.wn-ev').addEventListener('scroll', (e) => { WN.scroll.ev = e.target.scrollTop; });
  WN.root = h('div', { id: 'wn', class: 'sec', style: 'margin-top:0' }, h('div', { class: 'card wn' }, h('div', { class: 'wn-head' }, src, h('span', { id: 'wn-art', class: 'wn-art', text: 'No article read yet' }), next), strip, ph, panel), h('div', { id: 'wn-say', class: 'wn-sr', role: 'status', 'aria-live': 'polite' }));
  WN.root.addEventListener('focusin', (e) => { WN.inside = true; if (e.target.dataset && e.target.dataset.wn) WN.focusKey = e.target.dataset.wn; });
  document.addEventListener('focusin', (e) => { if (WN.root && !WN.root.contains(e.target)) WN.inside = false; });
  document.addEventListener('mousedown', (e) => { if (WN.root && !WN.root.contains(e.target)) WN.inside = false; });
  requestAnimationFrame(() => { wnPaintStrip(); wnPaintPanel(); wnFit(); setTimeout(wnFit, 400); }); addEventListener('resize', wnFit); return WN.root;
}
/*WNS-END*/
