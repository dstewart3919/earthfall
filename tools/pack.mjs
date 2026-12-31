// Packs src/ into pack/: one small file for the game and one for each worker, for a quick start. Run it before every release:
//   ESBUILD=/home/claude/efbuild/node_modules/esbuild/lib/main.js node tools/pack.mjs
// src/ stays the real source: index.html?code=plain runs it as it is, and the tests do that. three.js is not packed in, since the live map tiles must share the same copy.
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const root = path.dirname(path.dirname(fileURLToPath(import.meta.url))),
  { build } = createRequire(import.meta.url)(process.env.ESBUILD || 'esbuild');
// BENCH=1 (and ACORN): the same game with a stopwatch in every function, into bench/, for test/bench.py only (tools/timers.mjs). Never sent out
const T = process.env.BENCH ? (await import('./timers.mjs')).timers(root) : null,
  out = path.join(root, T ? 'bench' : 'pack');
const three = {
  name: 'three',
  setup(b) {
    b.onResolve({ filter: /^three$/ }, () => ({ path: 'three', external: true }));
  },
};
fs.rmSync(out, { recursive: true, force: true });
const options = {
  outdir: out,
  entryNames: '[name]',
  bundle: true,
  format: 'esm',
  target: 'es2022',
  minify: true,
  legalComments: 'inline',
  charset: 'utf8',
  nodePaths: [path.join(root, 'node_modules')],
  plugins: [three],
  logLevel: 'warning',
  logOverride: { 'import-is-undefined': 'error' }, // a name that is not there any more: stop, or it fails while you play
  metafile: true,
};
const from = l => l.map(f => path.join(root, 'src', f)),
  workers = ['destroy/cut.worker.js', 'ground/ground.worker.js', 'engine/maps.worker.js'];
const r = await build({ ...options, entryPoints: from(T ? workers : ['main.js', ...workers]) });
if (T) {
  await build({ ...options, entryPoints: from(['main.js', ...workers]), plugins: [three, T.plugin] }); // the workers too, each with a watch of its own
  fs.writeFileSync(path.join(out, 'timers.js'), T.runtime());
  for (const n of ['main.js', ...workers.map(w => path.basename(w))]) {
    const f = path.join(out, n);
    fs.writeFileSync(f, "import './timers.js';\n" + fs.readFileSync(f, 'utf8'));
  }
  console.log('bench: a timer in', T.names.length, 'functions');
}
for (const [f, o] of Object.entries(r.metafile.outputs))
  console.log(path.relative(root, path.resolve(f)), Math.round(o.bytes / 1024) + ' KB', Object.keys(o.inputs).length + ' files');
