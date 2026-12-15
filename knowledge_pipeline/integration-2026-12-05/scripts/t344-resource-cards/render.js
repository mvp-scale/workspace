// T344 check harness: runs the World news block's wnConceptCard in node against saved feeds (a fake DOM; NOT a real browser).
// usage: node render.js <block-source: .js file or viewer.html> <feeds-dir> <out.json>
const fs = require('fs');
const [,, src, feeds, out] = process.argv;
class El {
  constructor(t) { this.tag = t; this.attrs = {}; this.kids = []; this.ls = {}; this.style = {}; }
  setAttribute(k, v) { this.attrs[k] = v; }
  addEventListener(k, f) { this.ls[k] = f; }
  append(...k) { this.kids.push(...k); }
  replaceChildren(...k) { this.kids = k; }
  set textContent(v) { this.kids = [String(v)]; }
}
global.document = { createElement: (t) => new El(t), createElementNS: (n, t) => new El(t), getElementById: () => null };
let text = fs.readFileSync(src, 'utf8');
if (src.endsWith('.html')) { const a = text.indexOf('/*WNS-START*/'), b = text.indexOf('/*WNS-END*/'); text = text.slice(a, b); }
const SV = new Set(['svg']);
function h(tag, a, ...kids) { const e = new El(tag); for (const k in (a || {})) { const v = a[k]; if (v == null || v === false) continue; if (k === 'text') e.textContent = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else e.setAttribute(k, v === true ? '' : String(v)); } for (const k of kids.flat(Infinity)) if (k != null && k !== false) e.append(typeof k === 'object' ? k : String(k)); return e; }
const B = new Function('h', 'document', 'window', 'localStorage', text + '\n;return { wnConceptCard, setSrc: (s) => { WN.src = s; } };')(h, document, {}, {});
const all = (e, f, acc = []) => { if (typeof e === 'string') return acc; if (f(e)) acc.push(e); e.kids.forEach((k) => all(k, f, acc)); return acc; };
const flat = (e) => typeof e === 'string' ? e : e.kids.map(flat).join('');
function lines(e, acc = []) { if (typeof e === 'string') { acc.push(e); return acc; } if (e.kids.every((k) => typeof k === 'string' || ['span', 'b'].includes(k.tag))) { const t = e.kids.map(flat).join(' | '); if (t) acc.push(t); return acc; } e.kids.forEach((k) => lines(k, acc)); return acc; }
const J = (f) => JSON.parse(fs.readFileSync(feeds + '/' + f, 'utf8'));
const kn = J('knowledge.json'), v = { k: kn.knowledge, art: kn.articles || {}, d: J('developments.json'), cn: J('concepts.json') };
B.setSrc('area:mix');
const card = B.wnConceptCard(v);
const det = all(card, (e) => e.attrs && e.attrs.id === 'wn-cdet')[0];
const tiles = all(card, (e) => e.attrs && String(e.attrs['data-wn'] || '').startsWith('cm-'));
const res = {};
for (const t of tiles) { t.ls.click(); res[t.attrs['data-wn'].slice(3)] = lines(det); }
fs.writeFileSync(out, JSON.stringify(res, null, 1));
console.log(src, 'cards:', Object.keys(res).length);
