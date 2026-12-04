// Appends ONE note line that carries extra fields (withdraws / supersedes / by), through the kit's own writer (cp.mjs append()),
// so the engine still checks, chains and warns on it. cp.mjs's `note` verb cannot set extra fields; this is the only reason this file exists.
// Usage: node append_marker.mjs <project-dir> '<json of the line, without ts/id/prev>' [kit-dir]
// Reads cp.mjs from the project dir (the copy's own kit), never from the real ledger unless that is the project named.
import { pathToFileURL } from 'node:url';
import { resolve, join } from 'node:path';

const [project, json, kit] = process.argv.slice(2);   // kit (optional) = folder holding cp.mjs when the project has none
if (!project || !json) { console.log('usage: node append_marker.mjs <project-dir> <line-json>'); process.exit(2); }
const { append } = await import(pathToFileURL(join(resolve(kit || project), 'cp.mjs')).href);
const line = JSON.parse(json);
if (line.kind !== 'note') { console.log('refused: append_marker writes notes only'); process.exit(1); }
const r = append(resolve(project), [line], { who: line.who ?? 'cp' });
if (!r.ok) { console.log(`refused: ${r.why}${r.fix ? `\n  fix: ${r.fix}` : ''}`); process.exit(1); }
console.log(`${r.ids.join(', ')} appended${r.warnings.length ? `; warned: ${r.warnings.map((w) => `${w.rule} (${w.text}; fix: ${w.fix})`).join('; ')}` : ''}`);
