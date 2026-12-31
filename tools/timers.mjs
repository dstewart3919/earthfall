/* The benchmark build's timers: an esbuild plugin that puts a stopwatch round every function while it packs.
   Nothing in src/ knows of it, and the game that is played (pack/) is built without it, so it holds no trace of a timer.
     BENCH=1 ESBUILD=... ACORN=... node tools/pack.mjs     writes bench/ instead of pack/
     python3 test/bench.py                                 is not run by itself: BENCH=1 python3 test/run.py bench
   Each function counts its calls, its whole time and its own time (without what it called). Functions that wait
   (async, generators) are kept apart: from start to end, waiting included. Each worker has a stopwatch of its own (__T there). */
import { createRequire } from 'node:module';
import path from 'node:path';
import fs from 'node:fs';

/* what runs in the page. a: a function starts, b: it ends. The stopwatch's own cost is measured (tune) and taken off */
const RUNTIME = `
const N=NAMES.length+400, names=NAMES.slice(), f=()=>new Float64Array(N), now=()=>performance.now();
const calls=f(), all=f(), own=f(), most=f(), kids=f(), deep=f(), waits=f(), waited=f(), S=new Int32Array(4096), K=new Float64Array(4096), C=new Float64Array(4096);
let sp=0, on=false, start=0, inner=0, outer=0;
const T=globalThis.__T={
  names,
  a(i){ if(!on) return -1; sp++; S[sp]=i; K[sp]=0; C[sp]=0; deep[i]++; return now(); },
  b(i,t){
    if(t<0) return;
    const d=now()-t; if(sp<=0||S[sp]!==i) return;
    calls[i]++; own[i]+=d-K[sp]; kids[i]+=C[sp]; if(--deep[i]===0) all[i]+=d; if(d>most[i]) most[i]=d;
    sp--; if(sp>0){ K[sp]+=d; C[sp]++; }
  },
  w(i,t){ if(on&&t>=start){ waits[i]++; waited[i]+=now()-t; } },
  id(n){ let i=names.indexOf(n); if(i<0){ if(names.length>=N) return N-1; i=names.push(n)-1; } return i; },
  top(){ return sp>0 ? names[S[sp]] : 'page'; },
  begin(){ for(const x of [calls,all,own,most,kids,deep,waits,waited]) x.fill(0); sp=0; start=now(); on=true; },
  end(){ on=false; return this.report(); },
  tune(){
    const n=60000, i=this.id('(stopwatch)'), j=this.id('(stopwatch 2)');
    this.begin(); const p=this.a(j); let t0=now(); for(let k=0;k<n;k++){ const t=T.a(i); T.b(i,t); } const d=now()-t0; this.b(j,p); on=false;
    inner=own[i]/n; outer=Math.max(0,d/n-inner);
    return [inner*1000,outer*1000];
  },
  report(){
    const o=[]; for(let i=0;i<names.length;i++) if(calls[i]||waits[i]) o.push({name:names[i],calls:calls[i],all:all[i],own:Math.max(0,own[i]-calls[i]*inner-kids[i]*outer),most:most[i],waits:waits[i],waited:waited[i]});
    return {ms:now()-start,functions:o};
  },
};
T.begin(); // the loading itself is timed too, until the test asks for something else
`;

export function timers(root) {
  const acorn = createRequire(import.meta.url)(process.env.ACORN || 'acorn'),
    names = [],
    src = path.join(root, 'src') + path.sep;
  /** a name for a function: its own, or that of what it is given to */
  const label = (n, up) => {
    if (n.id) return n.id.name;
    for (let i = up.length - 1; i >= 0; i--) {
      const p = up[i];
      if ((p.type === 'Property' || p.type === 'MethodDefinition' || p.type === 'PropertyDefinition') && p.value === n)
        return (p.kind === 'get' || p.kind === 'set' ? p.kind + ' ' : '') + (p.key.name ?? p.key.value ?? '[..]');
      if (p.type === 'VariableDeclarator' && p.init === n) return p.id.name || '{..}';
      if (p.type === 'AssignmentExpression' && p.right === n) return p.left.name || p.left.property?.name || '=';
      break;
    }
    return '';
  };
  const time = (file, s) => {
    const rel = path.relative(src, file).replace(/\.js$/, ''),
      ast = acorn.parse(s, { ecmaVersion: 2023, sourceType: 'module', locations: true }),
      ins = [];
    const walk = (n, up, inside) => {
      if (!n || typeof n.type !== 'string') return;
      let here = inside;
      if (/Function/.test(n.type)) {
        const own = label(n, up);
        here = own ? (inside && !own.startsWith(inside) ? inside + '.' + own : own) : (inside || 'file') + ' > line ' + n.loc.start.line;
        const i = names.push(rel + ': ' + here) - 1,
          slow = n.async || n.generator,
          open = slow ? `const __t=performance.now();try{` : `const __t=__T.a(${i});try{`,
          shut = slow ? `}finally{__T.w(${i},__t)}` : `}finally{__T.b(${i},__t)}`;
        if (n.body.type === 'BlockStatement' && n.body.end - n.body.start === 2) ins.push([n.body.start + 1, open + shut, 1]); // {}
        else if (n.body.type === 'BlockStatement') ins.push([n.body.start + 1, open, 1], [n.body.end - 1, shut, 0]);
        else {
          const at = s.lastIndexOf('=>', n.body.start) + 2;
          ins.push([at, '{' + open + 'return (', 1], [n.end, ')' + shut + '}', 0]);
        }
        if (own) here = own;
      }
      const next = [...up, n];
      for (const k in n) {
        if (k === 'loc') continue;
        const v = n[k];
        if (Array.isArray(v)) v.forEach(c => walk(c, next, here));
        else if (v && typeof v === 'object') walk(v, next, here);
      }
    };
    walk(ast, [], '');
    // where several meet in one place: what closes an inner function first, then the outer; inner ones were found later
    const q = ins.map((x, k) => [...x, k]).sort((a, b) => a[0] - b[0] || a[2] - b[2] || (a[2] ? a[3] - b[3] : b[3] - a[3]));
    let out = '',
      last = 0;
    for (const [at, t] of q) {
      out += s.slice(last, at) + t;
      last = at;
    }
    out += s.slice(last);
    try {
      acorn.parse(out, { ecmaVersion: 2023, sourceType: 'module' }); // a timer in the wrong place stops the build here
    } catch (e) {
      throw new Error(rel + ': ' + e.message + ' near ' + out.slice(Math.max(0, e.pos - 160), e.pos + 40));
    }
    return out;
  };
  return {
    names,
    plugin: {
      name: 'timers',
      setup(b) {
        b.onLoad({ filter: /\.js$/ }, a => (a.path.startsWith(src) ? { contents: time(a.path, fs.readFileSync(a.path, 'utf8')), loader: 'js' } : undefined));
      },
    },
    runtime: () => '{const NAMES=' + JSON.stringify(names) + ';' + RUNTIME + '}\n',
  };
}
