/* Writes src/README.md: every file, by folder, with the first sentence of its own head comment. Run it after adding a file:
     node tools/map.mjs */
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const src = path.join(path.dirname(path.dirname(fileURLToPath(import.meta.url))), 'src');
const about = {
  '.': 'Start here',
  systems: 'The parts of a frame, one file each, in the form of the Predator Engine. SYSTEMS.md lists them',
  game: 'The game itself: the loop, hands, the screen, getting about',
  engine: 'Shared by everything: units, switches, light, noise, loading of maps',
  ground: 'The ground of a world: its shape, its look, damage, lava, sea, fire',
  air: 'Air, clouds, weather, auroras, meteors',
  worlds: 'The worlds: what they are, where they stand, time, the belt, the comet, other suns',
  deep: 'Deep space: gas, the pulsar, the black hole, the edge of the sun’s reach',
  sun: 'The sun, and how it dies',
  destroy: 'Weapons, breaking worlds up, and everything that flies off them',
  ship: 'The ship: flight, engines, re-entry, the cockpit',
  jump: 'The jump drive and near light speed',
  map: 'The star map and the way out to it',
  picture: 'The passes that turn the scene into the finished picture',
  ui: 'Finding your way, the telescope, sound',
};
const first = f => {
  const s = fs.readFileSync(f, 'utf8');
  const m = s.match(/^\/\*\*?([\s\S]*?)\*\/|^((?:\/\/[^\n]*\n)+)/);
  if (!m) return '';
  const rows = (m[1] || m[2].replace(/^\/\/ ?/gm, '')).split('\n');
  const list = rows.findIndex((r, i) => i && /^\s*(\d+\. |- |\S(.{0,22}\S)? {2,}\S)/.test(r));
  const text = rows.slice(0, list < 0 ? rows.length : list).join(' ').replace(/\s+/g, ' ').trim();
  const end = text.search(/[.:](?= [A-Z(]|$)/);
  let one = (end > 0 ? text.slice(0, end) : text).replace(/[.:]$/, '').replace(/\|/g, '/');
  if (one.length > 150) one = one.slice(0, one.lastIndexOf(one.slice(60, 150).includes(': ') ? ': ' : ' ', 150)).replace(/[,;:]$/, '') + (one.slice(60, 150).includes(': ') ? '' : ' …');
  return one;
};
let out = '# Where everything is\n\nMade by `node tools/map.mjs` from the head comment of each file. `vendor/` holds other projects’ code, unchanged.\n';
for (const d of Object.keys(about)) {
  const files = fs.readdirSync(path.join(src, d)).filter(f => f.endsWith('.js')).sort();
  out += `\n## ${d === '.' ? 'src' : d + '/'}\n\n${about[d]}.\n\n| File | What it does | Lines |\n| --- | --- | --- |\n`;
  for (const f of files) out += `| \`${f}\` | ${first(path.join(src, d, f))} | ${fs.readFileSync(path.join(src, d, f), 'utf8').split('\n').length} |\n`;
}
const missing = fs.readdirSync(src, { withFileTypes: true }).filter(e => e.isDirectory() && e.name !== 'vendor' && !about[e.name]);
if (missing.length) console.log('no description for: ' + missing.map(e => e.name).join(', '));
fs.writeFileSync(path.join(src, 'README.md'), out);

// src/SYSTEMS.md: every system, what it needs, its settings, and the order of the frame
const dir = path.join(src, 'systems'),
  S = fs.readdirSync(dir).filter(f => f.endsWith('.js') && f !== 'index.js').map(f => {
    const t = fs.readFileSync(path.join(dir, f), 'utf8'),
      list = re => ((t.match(re) || [])[1] || '').replace(/['\s]/g, '').split(',').filter(Boolean).join(', ');
    return {
      f,
      key: (t.match(/static key = '(\w+)'/) || [])[1],
      label: (t.match(/label: '([^']+)'/) || [])[1],
      needs: list(/static needs = \[([^\]]*)\]/),
      groups: list(/groups: \[([^\]]*)\]/),
      steps: [...t.matchAll(/core\.step\(\s*'\w+',\s*'([^']+)',[^;]*?(\d+),?\s*\);/g)].map(m => [+m[2], m[1]]),
    };
  });
let sy = '# Systems\n\nMade by `node tools/map.mjs`. The form is the Predator Engine’s: a class with `key`, `needs`, `init(R)`, steps with their place in the frame, `line()` for the report. To add one: a file in `systems/` that ends with `Predator.auto(...)`, and its line in `systems/index.js`.\n\n| System | Key | Needs | Settings (`localStorage space-engine-…`) |\n| --- | --- | --- | --- |\n';
for (const s of S) sy += `| [${s.label}](systems/${s.f}) | \`${s.key}\` | ${s.needs || 'nothing'} | ${s.groups || 'none'} |\n`;
sy += '\n## The order of a frame\n\n| Place | System | What it does |\n| --- | --- | --- |\n';
for (const [at, what, l] of S.flatMap(s => s.steps.map(q => [...q, s.label])).sort((a, b) => a[0] - b[0])) sy += `| ${at} | ${l} | ${what} |\n`;
fs.writeFileSync(path.join(src, 'SYSTEMS.md'), sy);
