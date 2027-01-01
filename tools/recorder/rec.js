/* Only in the separate test copy (tools/recorder/make.sh), never in the game: writes down every jolt while you play, what
   was going on in that frame, and how it went on the whole. Saved in the copy's own store every ten seconds, where Claude
   can read it (collection "runs"). */
(() => {
  const G = {}, // what was asked of the graphics chip in this frame
    add = (k, n) => (G[k] = Math.round(((G[k] || 0) + n) * 10) / 10),
    size = x => (x == null ? 0 : typeof x === 'number' ? x : x.byteLength !== undefined ? x.byteLength : (x.width || 0) * (x.height || 0) * 4),
    P = WebGL2RenderingContext.prototype,
    wrap = (name, what) => {
      const f = P[name];
      P[name] = function (...a) {
        const t = performance.now(),
          r = f.apply(this, a),
          ms = performance.now() - t;
        what(a);
        if (ms > 1.5) add('ms ' + name, ms);
        return r;
      };
    },
    last = a => size(a[a.length - 1]) / 1024;
  wrap('bufferData', a => (add('buf new', 1), add('KB buf', size(a[1]) / 1024)));
  wrap('bufferSubData', a => add('KB buf', size(a[2]) / 1024));
  wrap('texSubImage2D', a => add('KB tex', last(a)));
  wrap('texSubImage3D', a => add('KB tex', last(a)));
  wrap('texImage2D', a => (add('tex new', 1), add('KB tex', last(a))));
  wrap('texStorage2D', () => add('tex new', 1));
  wrap('texStorage3D', () => add('tex new', 1));
  wrap('generateMipmap', () => add('mips', 1));
  wrap('linkProgram', () => add('shader', 1));
  wrap('readPixels', () => add('read', 1));
  wrap('getBufferSubData', () => add('read', 1));
  wrap('getParameter', () => add('ask', 1));
  wrap('getProgramParameter', () => add('ask', 1));

  const run = {
      id: new Date().toISOString().replace(/[:.]/g, '-'),
      phone: navigator.userAgent,
      screen: [screen.width, screen.height, devicePixelRatio].join(' x '),
      started: Date.now(),
    },
    jolts = [],
    tens = [], // ten seconds at a time
    marks = [];
  let js = 0,
    sys = {},
    began = 0,
    prev = 0,
    usual = 16.7,
    ten = [],
    tenAt = 0,
    wired = false,
    dirty = false,
    note = null;
  const r1 = x => Math.round(x * 10) / 10;
  const now = () => {
    const e = window.__ef,
      s = e.Ship,
      g = e.here().ground;
    return {
      mode: e.state.mode,
      at: e.here().name,
      alt: r1(s.alt * 10) / 10,
      v: Math.round(s.speed * 100) / 100,
      land: s.landed ? 1 : 0,
      auto: s.auto || '',
      px: e.renderer.domElement.width + 'x' + e.renderer.domElement.height,
      programs: e.renderer.info.programs.length,
      ground: g && g.stats ? [g.stats.patches, g.stats.building, g.stats.late, g.stats.fresh, g.stats.again] : [],
      draws: e.renderer.info.render.calls,
    };
  };
  /* time each system's share; a phone's clock may only count whole milliseconds */
  const wire = () => {
    wired = true;
    for (const s of window.__ef.Predator.steps) {
      const f = s.fn;
      s.fn = function (...a) {
        const t = performance.now();
        f.apply(this, a);
        const d = performance.now() - t;
        if (d >= 0.5) sys[s.sys.slice(5)] = r1((sys[s.sys.slice(5)] || 0) + d);
      };
    }
    for (const s of window.__ef.Predator.passes) {
      const f = s.run;
      s.run = function (...a) {
        const t = performance.now();
        f.apply(this, a);
        const d = performance.now() - t;
        if (d >= 0.5) sys.picture = r1((sys.picture || 0) + d);
      };
    }
  };
  const ask = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = f =>
    ask(t => {
      const a = performance.now();
      f(t);
      js += performance.now() - a;
    });
  const clear = o => {
    for (const k in o) delete o[k];
  };
  let was = null; // the frame before: a jolt shows one frame after the work that made it
  const tick = t => {
    ask(tick);
    const e = window.__ef;
    if (!e || !e.Predator || !e.Predator.R || document.getElementById('hud').hidden) return;
    if (!wired) {
      wire();
      began = prev = tenAt = t;
      return;
    }
    const gap = t - prev;
    prev = t;
    const it = { js: r1(js), sys: { ...sys }, gl: { ...G }, job: { ...e.Budget.spent } };
    js = 0;
    sys = {};
    clear(G);
    if (gap < 1500) {
      ten.push(gap);
      usual += (Math.min(gap, usual * 3) - usual) * 0.02;
      if (gap > Math.max(usual * 1.7, usual + 12) && t - began > 1500) {
        const j = { t: Math.round(t - began) / 1000, ms: Math.round(gap), usual: r1(usual), here: it, before: was, ...now() };
        jolts.push(j);
        if (jolts.length > 260) {
          let k = 0;
          for (let i = 1; i < jolts.length - 40; i++) if (jolts[i].ms < jolts[k].ms) k = i;
          jolts.splice(k, 1); // the small old ones go first
        }
        dirty = true;
        show();
      }
    }
    was = it;
    if (t - tenAt > 10000) {
      const s = ten.slice().sort((a, b) => a - b),
        q = p => r1(s[Math.min(s.length - 1, Math.floor(s.length * p))] || 0);
      tens.push({ t: Math.round((t - began) / 1000), frames: s.length, mid: q(0.5), p95: q(0.95), p99: q(0.99), worst: q(1), ...now() });
      if (tens.length > 180) tens.shift();
      ten = [];
      tenAt = t;
      dirty = true;
      save();
    }
  };
  ask(tick);
  for (const type of ['error', 'unhandledrejection'])
    addEventListener(type, e => {
      (run.errors ||= []).push(String((e.reason && e.reason.stack) || e.message || e.reason).slice(0, 300));
      run.errors.length = Math.min(run.errors.length, 20);
      dirty = true;
    });

  /* ---------- where it goes ---------- */
  let db = null,
    busy = false,
    state = 'starting';
  const text = () => JSON.stringify({ ...run, seconds: Math.round((prev - began) / 1000), jolts, tens, marks });
  async function save() {
    if (!db || busy || !dirty) return;
    busy = true;
    dirty = false;
    try {
      await db.doc('runs/' + run.id).set({ v: 1, saved: Date.now(), text: text() });
      state = 'saved';
    } catch (e) {
      state = 'not saved';
      dirty = true;
    }
    busy = false;
    show();
  }
  if (window.claude && window.claude.use)
    window.claude.use('db').then(d => {
      db = d;
      state = d ? 'saving' : 'tap Copy';
      show();
    });
  else state = 'tap Copy';

  /* ---------- the strip on the screen ---------- */
  const box = document.createElement('div');
  box.style.cssText =
    'position:fixed;left:10px;top:calc(190px + env(safe-area-inset-top));z-index:9;display:flex;gap:6px;align-items:center;font:12px/1.2 system-ui,sans-serif;color:#cfe;background:rgba(6,10,14,.78);border:1px solid #2b4a44;border-radius:10px;padding:4px 6px 4px 10px;white-space:nowrap';
  const say = document.createElement('span'),
    button = (label, f) => {
      const b = document.createElement('button');
      b.textContent = label;
      b.style.cssText = 'min-height:32px;padding:0 10px;font:600 12px system-ui,sans-serif;border-radius:8px';
      b.addEventListener('click', f);
      return b;
    };
  const mark = button('Lag!', () => {
      marks.push({ t: Math.round(prev - began) / 1000, ...now() });
      dirty = true;
      note = 'marked';
      show();
      setTimeout(() => ((note = null), show()), 1200);
    }),
    copy = button('Copy', async () => {
      try {
        await navigator.clipboard.writeText(text());
        note = 'copied';
      } catch (e) {
        note = 'could not copy';
      }
      show();
      setTimeout(() => ((note = null), show()), 1500);
    });
  box.append(say, mark, copy);
  function show() {
    say.textContent = note || `Lag recorder: ${jolts.length} jolts, ${state}`;
    copy.style.display = db ? 'none' : '';
  }
  show();
  addEventListener('DOMContentLoaded', () => document.body.append(box));
  addEventListener('visibilitychange', () => document.hidden && save());
  window.__rec = { jolts, tens, marks, text }; // for the test
})();
