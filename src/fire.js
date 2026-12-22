// Fire that spreads over the ground (the model from Worldshatter): a 256 x 128 grid over the planet, stepped
// 15 times a second. Hits ignite cells; burning cells light their neighbours, use up fuel and leave char.
// It is fed by attacks: once nothing has hit for a while it stops spreading, then goes out, leaving scorch.
// The grid is only the simulation. The flames you see are drawn per pixel in the terrain shader, with the
// grid looked up through noise, so fronts are ragged at any distance instead of following the cells.
import * as THREE from 'three';
import { clamp } from './world.js';

const W = 256, H = 128, N = W * H, STEP = 1 / 15, SPREAD = 0.13, CALM = 8, DIE_AFTER = 10;
const data = new Uint8Array(N * 2);
export const tex = new THREE.DataTexture(data, W, H, THREE.RGFormat); tex.wrapS = THREE.RepeatWrapping; tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.needsUpdate = true;
export const Fire = {
  f: new Float32Array(N), nf: new Float32Array(N), fuel: new Float32Array(N), fuel0: new Float32Array(N), ch: new Float32Array(N), cw: new Float32Array(H), jump: new Int32Array(H),
  acc: 0, burning: 0, active: false, lastHit: -1e9,
  /** landAt(x, y, z) -> true where there is land to burn (z is north) */
  init(landAt) {
    for (let j = 0; j < H; j++) { const la = ((j + 0.5) / H - 0.5) * Math.PI, cl = Math.cos(la), sl = Math.sin(la); this.cw[j] = cl; this.jump[j] = Math.min(W >> 1, Math.max(1, Math.round(1 / cl)));
      for (let i = 0; i < W; i++) { const lo = ((i + 0.5) / W - 0.5) * 2 * Math.PI; this.fuel0[j * W + i] = landAt(cl * Math.cos(lo), cl * Math.sin(lo), sl) ? 1 : 0.12; } } // the sea barely burns
    this.reset();
  },
  reset() { this.f.fill(0); this.ch.fill(0); this.fuel.set(this.fuel0); this.active = false; this.burning = 0; this.upload(); },
  ignite(dir, ang, amt, now) {
    const la = Math.asin(clamp(dir.z, -1, 1)), lo = Math.atan2(dir.y, dir.x), cr = Math.cos(ang);
    const j0 = Math.max(0, Math.floor(((la - ang) / Math.PI + 0.5) * H)), j1 = Math.min(H - 1, Math.floor(((la + ang) / Math.PI + 0.5) * H));
    for (let j = j0; j <= j1; j++) { const lat = ((j + 0.5) / H - 0.5) * Math.PI, cl = Math.cos(lat), sl = Math.sin(lat), span = cl > 0.02 ? Math.min(Math.PI, (ang / cl) * 1.05) : Math.PI;
      const i0 = Math.floor(((lo - span) / (2 * Math.PI) + 0.5) * W), i1 = Math.floor(((lo + span) / (2 * Math.PI) + 0.5) * W);
      for (let ii = i0; ii <= i1 && ii < i0 + W; ii++) { const i = ((ii % W) + W) % W, lon = ((i + 0.5) / W - 0.5) * 2 * Math.PI, c = cl * Math.cos(lon) * dir.x + cl * Math.sin(lon) * dir.y + sl * dir.z;
        if (c >= cr && this.fuel[j * W + i] > 0.05) this.f[j * W + i] = Math.min(1, this.f[j * W + i] + amt * (0.4 + 0.6 * (1 - (1 - c) / (1 - cr + 1e-6)))); } }
    this.active = true; this.lastHit = now;
  },
  /** the end: fire takes the whole planet, sea and all. k runs 0..1 while the cracks open */
  engulf(k, now, all = false) {
    if (all) { this.f.fill(1); for (let n = 0; n < N; n++) if (this.ch[n] < 0.85) this.ch[n] = 0.85; } // by the burst the whole surface is alight and charred, however fast the end came
    if (!this.rnd) { const gw = 24, gh = 12, g = Float32Array.from({ length: (gw + 1) * (gh + 1) }, () => Math.random()); this.rnd = new Float32Array(N); // patchy, so it sweeps across in tongues
      for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const u = i / W * gw, v = j / H * gh, i0 = Math.floor(u), j0 = Math.floor(v), fu = u - i0, fv = v - j0, a = g[j0 * (gw + 1) + i0 % gw], b = g[j0 * (gw + 1) + (i0 + 1) % gw], c = g[(j0 + 1) * (gw + 1) + i0 % gw], d = g[(j0 + 1) * (gw + 1) + (i0 + 1) % gw];
        this.rnd[j * W + i] = 0.65 * ((a + (b - a) * fu) * (1 - fv) + (c + (d - c) * fu) * fv) + 0.35 * Math.random(); } }
    const lim = k * 1.3; for (let n = 0; n < N; n++) if (this.rnd[n] < lim) { this.fuel[n] = 1; if (this.f[n] < 1) this.f[n] = Math.min(1, this.f[n] + 0.12); }
    this.active = true; this.lastHit = now;
  },
  update(dt, now) {
    if (!this.active) return;
    this.acc += dt; let n = 0;
    while (this.acc >= STEP && n < 2) { this.acc -= STEP; this.step(STEP, now); n++; }
    if (n) this.upload();
  },
  step(dt, now) {
    const { f, nf, fuel, ch } = this, calm = Math.max(0, now - this.lastHit), sp = SPREAD * dt * Math.exp(-calm / CALM), die = calm > DIE_AFTER ? Math.min(1, (calm - DIE_AFTER) / 6) : 0;
    nf.set(f); let burn = 0, tot = 0;
    for (let j = 0; j < H; j++) { const row = j * W, cw = this.cw[j], jm = this.jump[j];
      for (let i = 0; i < W; i++) { const k = row + i, fi = f[k]; tot += cw;
        if (fi < 0.12) { if (fi > 0) nf[k] -= fi * 0.6 * dt + 0.002; continue; }
        burn += cw; fuel[k] = Math.max(0, fuel[k] - dt * 0.07 * fi); ch[k] = Math.min(1, ch[k] + dt * 0.9 * fi);
        nf[k] += (fuel[k] > 0.22 ? dt * 0.8 * (1 - die) : -dt * 0.3) - dt * 0.45 * die;
        const s = sp * fi, L = row + ((i - jm + W) % W), Rr = row + ((i + jm) % W);
        if (fuel[L] > 0.2) nf[L] += s * (0.4 + Math.random()); if (fuel[Rr] > 0.2) nf[Rr] += s * (0.4 + Math.random());
        if (j > 0 && fuel[k - W] > 0.2) nf[k - W] += s * (0.4 + Math.random()); if (j < H - 1 && fuel[k + W] > 0.2) nf[k + W] += s * (0.4 + Math.random()); } }
    for (let k = 0; k < N; k++) f[k] = nf[k] < 0 ? 0 : nf[k] > 1 ? 1 : nf[k];
    this.burning = burn / tot; if (burn === 0 && calm > DIE_AFTER + 8) this.active = false;
  },
  upload() { for (let k = 0; k < N; k++) { data[k * 2] = this.f[k] * 255; data[k * 2 + 1] = this.ch[k] * 255; } tex.needsUpdate = true; }
};
