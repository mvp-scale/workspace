// Headless check for a v2 page, no browser. Usage: node harness.mjs <page> [data.json]
// Stubs h(), runs shared.js + <page>.js against real /data, walks the tree, prints the measures. Pass line is the page's own; this prints the facts.
import { readFileSync } from 'node:fs'; import { dirname, join } from 'node:path';
const dir = dirname(new URL(import.meta.url).pathname); const page = process.argv[2];
const D = JSON.parse(readFileSync(process.argv[3] || '/tmp/claude-0/s/793160988371/scratchpad/data.json', 'utf8'));
function h(tag, a, ...kids) { const n = { tag, a: a || {}, kids: [] }; if (n.a.text != null) n.kids.push(String(n.a.text)); for (const k of kids.flat(Infinity)) if (k != null && k !== false) n.kids.push(typeof k === 'object' ? k : String(k)); return n; }
const ago = (ts) => { const s = Math.max(0, (Date.now() - new Date(ts).getTime()) / 1000); return s < 90 ? 'just now' : s < 5400 ? `${Math.round(s / 60)} min ago` : s < 129600 ? `${Math.round(s / 3600)} h ago` : `${Math.round(s / 86400)} d ago`; };
const set = () => {}, go = () => {}, open = () => {}, tone = (t) => t.tone, live = (l) => l, grp = (t) => t.status;
const src = readFileSync(join(dir, 'shared.js'), 'utf8') + '\n' + readFileSync(join(dir, page + '.js'), 'utf8') + `\nreturn V2.${page}();`;
const tree = new Function('h', 'ago', 'set', 'go', 'open', 'tone', 'live', 'grp', 'D', 'document', src)(h, ago, set, go, open, tone, live, grp, D, {});
const text = (n) => (typeof n === 'string' ? n : n.kids.map(text).join(' '));
const find = (n, f, out = []) => { if (typeof n === 'string') return out; if (f(n)) out.push(n); n.kids.forEach((k) => find(k, f, out)); return out; };
const all = text(tree), strip = find(tree, (n) => n.a['data-v2'] === 'strip')[0];
const words = (s) => s.split(/\s+/).filter(Boolean).length;
const ev = find(tree, (n) => n.a['data-v2'] === 'event');
console.log(JSON.stringify({ page, strip: !!strip, state: find(tree, (n) => n.a['data-v2'] === 'state').length === 1, events: ev.length, eventsEndingAgo: ev.filter((e) => /(ago|just now)\s*$/.test(text(e).trim())).length,
  link: find(tree, (n) => n.a['data-v2'] === 'link').length, asof: find(tree, (n) => n.a['data-v2'] === 'asof').length, stripWords: strip ? words(text(strip)) : null, pageWords: words(all),
  rawDates: (all.match(/20\d\d-\d\d-\d\d|UTC/g) || []).length, clickTargets: find(tree, (n) => typeof n.a.onclick === 'function').length }, null, 1));
