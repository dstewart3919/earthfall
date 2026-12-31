/* The height of the water along every river, set by the game's own ground (src/ground/height.js), so that no river runs
   above the land beside it. After tools/make_rivers.py, which leaves a first guess; needs the raw maps it writes to RAW.
     RAW=<folder> node tools/make_river_levels.mjs
   Writes the levels back into assets/earth_rivers.bin. */
import fs from 'fs';
import { makeHeight } from '../src/ground/height.js';
import { readRivers } from '../src/ground/rivers.js';
import { HEIGHT_EXAG, R } from '../src/engine/num.js';

const raw = n => {
    const b = fs.readFileSync(process.env.RAW + '/' + n);
    return b.buffer.slice(b.byteOffset, b.byteOffset + b.length);
  },
  H = makeHeight({ airless: false, s: 1, relief: null }, { list: [], melted: false }),
  file = fs.readFileSync('assets/earth_rivers.bin'),
  buf = file.buffer.slice(file.byteOffset, file.byteOffset + file.length),
  D = readRivers(buf);
H.setMap(new Uint8Array(raw('e.u8')), 4320, 2160, true);
H.setBed(new Uint8Array(raw('b.u8')), 1024, 512);
H.setLand({ E: new Uint16Array(raw('coast.u16')), w: 4096, h: 2048 }, null, null);
H.land.on; // without rivers: the ground they find
const n = D.lo.length,
  nr = D.first.length - 1,
  L = new Float32Array(n),
  at = (lo, la) => {
    const c = Math.cos(la);
    return Math.max(0, H.heightAt(c * Math.cos(lo), c * Math.sin(lo), Math.sin(la), 0.15)) / HEIGHT_EXAG;
  };
for (let i = 0; i < n; i++) {
  const a = [at(D.lo[i], D.la[i])];
  for (let k = 0; k < 12; k++) {
    const r = (k & 1 ? 2.2 : 1.1) / R,
      t = (k / 12) * 6.2832;
    a.push(at(D.lo[i] + (Math.cos(t) * r) / Math.cos(D.la[i]), D.la[i] + Math.sin(t) * r));
  }
  a.sort((x, y) => x - y);
  L[i] = a[3];
}
// where a river ends: at the sea, or in another
const cells = new Map(),
  key = (lo, la) => Math.round(lo * 800) + ',' + Math.round(la * 800);
const order = Array.from({ length: nr }, (_, r) => r).sort((a, b) => D.info[a * 2] - D.info[b * 2] || D.first[b + 1] - D.first[b] - (D.first[a + 1] - D.first[a]));
let joined = 0,
  worst = 0;
for (const r of order) {
  const a = D.first[r],
    b = D.first[r + 1] - 1,
    len = new Float32Array(b - a + 1);
  for (let i = a + 1; i <= b; i++)
    len[i - a] = len[i - a - 1] + Math.hypot((D.lo[i] - D.lo[i - 1]) * Math.cos(D.la[i]), D.la[i] - D.la[i - 1]) * R;
  let end = D.info[r * 2 + 1] & 1 ? 0 : L[b];
  if (end) {
    let best = 9;
    const u = Math.round(D.lo[b] * 800),
      v = Math.round(D.la[b] * 800);
    for (let y = -1; y <= 1; y++)
      for (let x = -1; x <= 1; x++)
        for (const i of cells.get(u + x + ',' + (v + y)) || []) {
          const d = Math.hypot((D.lo[i] - D.lo[b]) * Math.cos(D.la[b]), D.la[i] - D.la[b]) * R;
          if (d < best) {
            best = d;
            if (L[i] < end + 0.05) end = L[i];
          }
        }
    if (best < 9) joined++;
  }
  // never uphill, never over the land, and down to where it ends over its last 40 km
  let m = 1e9;
  for (let i = a; i <= b; i++) {
    const k = Math.exp(-(len[b - a] - len[i - a]) / 40);
    m = Math.min(m, Math.max(end, L[i] * (1 - k) + end * k));
    L[i] = Math.max(end, m);
  }
  const s = L.slice(a, b + 1);
  for (let i = a; i <= b; i++) {
    let w = 0,
      v = 0;
    for (let j = a; j <= b; j++) {
      const d = (len[j - a] - len[i - a]) / 6;
      if (Math.abs(d) > 2.5) continue;
      const g = Math.exp(-d * d);
      w += g;
      v += g * s[j - a];
    }
    L[i] = Math.min(s[i - a] + 0.004, v / w);
  }
  L[b] = end;
  for (let i = a + 1; i <= b; i++) L[i] = Math.min(L[i], L[i - 1]);
  for (let i = a; i <= b; i++) {
    const k = key(D.lo[i], D.la[i]);
    if (!cells.has(k)) cells.set(k, []);
    cells.get(k).push(i);
    if (i > a) worst = Math.max(worst, (L[i - 1] - L[i]) / Math.max(0.1, len[i - a] - len[i - a - 1]));
  }
}
const o = 12 + nr * 16 + n * 4,
  out = new Uint16Array(buf, o, n);
for (let i = 0; i < n; i++) out[i] = Math.round(L[i] * 4000);
fs.writeFileSync('assets/earth_rivers.bin', Buffer.from(buf));
console.log(nr, 'rivers,', joined, 'run into others; steepest', worst.toFixed(3));
