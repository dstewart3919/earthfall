/* Keeps src/ readable. Nothing it does changes the game: run tools/pack.mjs before and after, and apart from spaces and line
   ends inside shader text the packed code must be the same.
     PRETTIER=<path to prettier/index.mjs> ACORN=<path to acorn/dist/acorn.js> node tools/tidy.mjs [files]
   1. Code: prettier, with .prettierrc.json. One statement per line.
   2. Shader text over 140 letters a line: one statement per line, stepped in by its brackets. Lines with # are left alone.
   3. Comments over 120 letters: wrapped. A long one behind code moves above it.
   4. An empty line round every top-level function. */
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const need = createRequire(import.meta.url);
const prettier = await import(process.env.PRETTIER || 'prettier');
const acorn = need(process.env.ACORN || 'acorn');
const LONG = 140;
const WRAP = 120;

const files = process.argv.slice(2).length
  ? process.argv.slice(2)
  : fs
      .readdirSync(path.join(root, 'src'), { recursive: true })
      .filter(f => f.endsWith('.js') && !f.startsWith('vendor'))
      .map(f => path.join(root, 'src', f));

const read = text => {
  const comments = [];
  const tree = acorn.parse(text, { ecmaVersion: 'latest', sourceType: 'module', onComment: comments });
  return { tree, comments };
};

/** every template string in the tree, outermost only */
function templates(tree) {
  const found = [];
  const walk = n => {
    if (!n || typeof n !== 'object') return;
    if (Array.isArray(n)) return n.forEach(walk);
    if (n.type === 'TemplateLiteral') return void found.push(n);
    for (const k in n) if (k !== 'start' && k !== 'end') walk(n[k]);
  };
  walk(tree);
  return found;
}

/** put changes [from, to, text] into a string */
const patch = (s, list) =>
  list.sort((a, b) => b[0] - a[0]).reduce((t, [from, to, put]) => t.slice(0, from) + put + t.slice(to), s);

/** one long line of shader text: a new line after each ; { and before each }, but never inside (...), ${...} or a comment */
function breakLine(line) {
  const base = line.match(/^\s*/)[0];
  const out = [];
  let now = '', round = 0, deep = 0;
  const flush = () => {
    if (now.trim()) out.push(base + '  '.repeat(Math.max(0, deep)) + now.trim());
    now = '';
  };
  for (let i = base.length; i < line.length; i++) {
    const c = line[i], two = line.slice(i, i + 2);
    if (two === '//') { now += line.slice(i); break; }
    if (two === '/*') {
      const e = line.indexOf('*/', i + 2);
      if (e < 0) return line;
      const note = /;\s*$/.test(now);
      now += line.slice(i, e + 2);
      i = e + 1;
      if (note && !round) flush();
      continue;
    }
    if (two === '${') {
      let d = 0, j = i + 1;
      for (; j < line.length; j++) if (line[j] === '{') d++; else if (line[j] === '}' && --d === 0) break;
      if (j >= line.length) return line;
      now += line.slice(i, j + 1);
      i = j;
      continue;
    }
    if (c === '(') round++;
    if (c === ')') round--;
    if (round < 0) return line;
    if (c === '}' && !round) { flush(); deep--; now = '}'; if (/^\s*(else\b|;|,)/.test(line.slice(i + 1))) continue; flush(); continue; }
    now += c;
    if (round) continue;
    if (c === '{') { flush(); deep++; }
    // a comment right behind a statement stays on its line
    if (c === ';' && !/^\s*\/[/*]/.test(line.slice(i + 1))) flush();
  }
  flush();
  return out.join('\n');
}

function shaders(s) {
  const list = [];
  for (const t of templates(read(s).tree)) {
    const raw = s.slice(t.start + 1, t.end - 1);
    if (!/\b(vec[234]|float|gl_FragColor|void main)\b/.test(raw) || !raw.includes(';')) continue;
    // expressions that run over several lines are left out, with the lines they touch
    const held = t.expressions.map(e => [e.start - t.start - 1, e.end - t.start - 1]).filter(([a, b]) => raw.slice(a, b).includes('\n'));
    let at = 0, note = false;
    const lines = raw.split('\n').map((l, i) => {
      const from = at, to = at + l.length;
      at = to + 1;
      const inNote = note;
      const open = l.lastIndexOf('/*'), shut = l.lastIndexOf('*/');
      if (open > shut) note = true; else if (shut >= 0) note = false;
      const mixed = /;\s*\/\*[^\n]*?\*\/\s*\S/.test(l); // a statement, a note on it, and then more
      if ((l.length <= LONG && !mixed) || inNote || note || l.includes('#') || l.includes('\\n') || held.some(([a, b]) => a < to && b > from)) return l;
      const cut = breakLine(l);
      return i === 0 && cut !== l ? '\n' + cut : cut;
    });
    const put = lines.join('\n');
    if (put.replace(/\s/g, '') !== raw.replace(/\s/g, '')) throw new Error('shader text would change');
    if (put !== raw) list.push([t.start + 1, t.end - 1, put]);
  }
  return patch(s, list);
}

const fold = (words, first, next) => {
  const out = [];
  let line = first;
  for (const w of words.trim().split(/\s+/)) {
    if (line.length + w.length + 1 > WRAP && line.trim() !== first.trim()) { out.push(line.trimEnd()); line = next; }
    else if (line.length + w.length + 1 > WRAP && out.length) { out.push(line.trimEnd()); line = next; }
    line += w + ' ';
  }
  out.push(line.trimEnd());
  return out.join('\n');
};

/** a block comment, wrapped. A row that was full and runs on into the next is one sentence with it. 'word   what it is'
    rows and '1. ...' rows keep their label, and wrap under their text */
function block(value, pad) {
  const doc = value.startsWith('*');
  const rows = value.replace(/^\*/, '').split('\n').map(r => r.trimEnd());
  const list = r => /^\s*(?:\d+\. |- |localStorage |\w{1,2}: |\S(?:.{0,22}\S)? {2,}\S)/.test(r);
  const step = r => r.match(/^\s*/)[0].length;
  const joined = [];
  for (const r of rows) {
    const last = joined.at(-1);
    const on = joined.length && (joined.length === 1 || step(r) >= step(last.text)) && last.text.trim() && r.trim() && last.full && !list(r) && /^\s*["'(a-z0-9]/.test(r) && !/[.:;]$/.test(last.text);
    const more = joined.length && last.full && r.trim() && !list(r) && /[.:;]$/.test(last.text) && joined.length === 1 && rows.length === 2;
    if (on || more) { last.text += ' ' + r.trim(); last.full = r.length > 95; }
    else joined.push({ text: r, full: r.length > 95 });
  }
  const open = pad + (doc ? '/** ' : '/* ');
  const under = pad + (doc ? '    ' : '   ');
  const put = joined.map(({ text }, i) => {
    if (!text.trim()) return '';
    const left = i ? text.match(/^\s*/)[0] : '';
    const m = i && list(text) ? text.match(/^(\s*(?:\d+\. |- |\S(?:.{0,22}\S)? {2,}))(\S.*)$/) : null;
    if (m) return m[0].length <= WRAP ? m[0] : fold(m[2], m[1], ' '.repeat(m[1].length));
    if (i && text.length <= WRAP) return text;
    return fold(text, i ? left : open, i ? left : under);
  });
  return put.join('\n').trimEnd() + ' */';
}

function comments(s) {
  const { tree, comments: all } = read(s), list = [];
  const inside = templates(tree);
  for (const c of all) {
    if (inside.some(t => t.start < c.start && t.end > c.end)) continue;
    const from = s.lastIndexOf('\n', c.start - 1) + 1, before = s.slice(from, c.start), pad = before.match(/^\s*/)[0];
    const ends = s.indexOf('\n', c.end) < 0 ? s.length : s.indexOf('\n', c.end);
    const own = !before.trim(), last = !s.slice(c.end, ends).trim();
    if (own && last && c.type === 'Line' && ends - from > WRAP) list.push([c.start, c.end, fold(c.value, '// ', pad + '// ').trimStart()]);
    else if (own && last && c.type === 'Block' && s.slice(from, c.end).split('\n').some(l => l.length > WRAP)) {
      list.push([from, c.end, block(c.value, pad)]);
    } else if (!own && last && c.type === 'Line' && ends - from > LONG && !/^\s*[})\]]/.test(before))
      list.push([from, c.end, fold(c.value, pad + '// ', pad + '// ') + '\n' + before.trimEnd()]);
  }
  return patch(s, list);
}

function air(s) {
  const { tree, comments: all } = read(s), list = [];
  const own = c => !s.slice(s.lastIndexOf('\n', c.start - 1) + 1, c.start).trim();
  tree.body.forEach((n, i) => {
    if (!i) return;
    const prev = tree.body[i - 1], big = m => m.type !== 'ImportDeclaration' && s.slice(m.start, m.end).split('\n').length > 3;
    const turn = prev.type === 'ImportDeclaration' && n.type !== 'ImportDeclaration';
    if (!big(n) && !big(prev) && !turn) return;
    const c = all.find(k => k.start >= prev.end && k.end <= n.start && own(k));
    const at = s.lastIndexOf('\n', (c || n).start - 1) + 1;
    if (at > prev.end && s.slice(prev.end, at).split('\n').length <= 2) list.push([at, at, '\n']);
  });
  return patch(s, list);
}

const rules = JSON.parse(fs.readFileSync(path.join(root, '.prettierrc.json'), 'utf8'));
let changed = 0;
for (const f of files) {
  const was = fs.readFileSync(f, 'utf8');
  const nice = t => prettier.format(t, { ...rules, parser: 'babel' });
  const now = await nice(air(comments(await nice(shaders(was)))));
  if (now !== was) { fs.writeFileSync(f, now); changed++; }
}
console.log(files.length + ' files looked at, ' + changed + ' changed');
