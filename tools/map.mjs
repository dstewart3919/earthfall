/* Writes src/README.md: every file, by folder, with the first sentence of its own head comment. Run it after adding a file:
     node tools/map.mjs */
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const src = path.join(path.dirname(path.dirname(fileURLToPath(import.meta.url))), 'src');
const about = {
  '.': 'Start here',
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
