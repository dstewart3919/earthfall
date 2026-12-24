/* Time. Normally it runs as it does for you; it can be sped up to a day a second, stopped, or sent on to the next eclipse, sunrise, noon or night.
   Every place in the game is fixed to the turning Earth, so when the Earth turns it is the sky that is moved: the sun, the planets and the stars go round together, the Moon
   a little slower, once more every 29.5 days, always with the same face to the Earth (worlds.js: spin). All worlds turn once a day here, at the same rate.
   On the ground you turn with it. High up you do not: you hang still among the stars and watch the world turn below you. */
import { V3, eye, sunDir, SUN_AT, clamp, sstep, state } from './world.js';
import { WORLDS, EARTH, MOON, COMET, SUN } from './worlds.js';
import { sunShare, Light } from './light.js';
const TAU = Math.PI * 2, MONTH = 29.53, Z = new V3(0, 0, 1), S0 = SUN_AT.clone(), SUN_LAT = Math.asin(S0.clone().normalize().z), SUN_LON = Math.atan2(S0.y, S0.x), MOON_LON = Math.atan2(MOON.C.y, MOON.C.x), MOON_KM = MOON.C.length();
for (const w of WORLDS) w.C0 = w.C.clone();
export const Clock = { t: 0, rate: 1, to: null, nod: 0, frame: 0, onTurn: null, skyAngle: 0 }; // t: days since the start. rate: seconds of the game's day per second. to: a time it is running on to. nod: how far north the Moon's path is nudged (radians), so that an eclipse passes over you
/** the angle the sky has turned by (it goes west), and the Moon's place at a time, seen from the Earth's middle */
const turned = t => -TAU * t, sunLon = t => SUN_LON + turned(t);
const START = MOON_LON - SUN_LON; // how far the Moon was ahead of the sun at the start
const moonAhead = t => START + TAU * t / MONTH;
function moonAt(t, nod, out) { const ahead = moonAhead(t), near = Math.cos(ahead), la = SUN_LAT * near * (0.25 + 0.75 * Math.abs(near)) + nod * Math.max(0, near) ** 40, lo = sunLon(t) + ahead; return out.set(Math.cos(la) * Math.cos(lo), Math.cos(la) * Math.sin(lo), Math.sin(la)).multiplyScalar(MOON_KM); }
const sunAtT = (t, out) => out.copy(S0).normalize().applyAxisAngle(Z, turned(t));
const _a = new V3(), _b = new V3(), _c = new V3(), _q = { v: null };
/** the next time the Moon covers the sun as seen from a point on the Earth (unit direction). The path of the Moon is nudged so that it passes over exactly there */
export function nextEclipse(up) { const p = up.clone().multiplyScalar(EARTH.R), s = new V3(), m = new V3(); let best = null;
  for (let k = 1; k < 40 && !best; k++) { const t0 = ((TAU * k - ((START % TAU) + TAU) % TAU) / TAU) * MONTH; if (t0 < Clock.t + 0.15) continue; let bt = 0, bd = 9; for (let q = -0.3; q <= 0.3; q += 0.002) { const t = t0 + q; sunAtT(t, s); if (s.dot(up) < 0.42) continue; moonAt(t, 0, m).sub(p).normalize(); const d = Math.hypot(m.x * s.y - m.y * s.x, 0); if (d < bd) { bd = d; bt = t; } } // the moment they stand on the same line north and south
    if (bd > 0.0012) continue; let nod = 0; for (let i = 0; i < 12; i++) { sunAtT(bt, s); moonAt(bt, nod, m).sub(p).normalize(); nod += (Math.asin(s.z) - Math.asin(m.z)) * MOON_KM / (MOON_KM - 4000); } best = { t: bt, nod }; }
  return best; }
/** the next time the sun stands at a given height (sine) over a place, going up or down */
export function nextSun(up, want, rising) { const s = new V3(); let last = sunAtT(Clock.t + 0.01, s).dot(up); for (let q = 0.012; q < 1.05; q += 0.002) { const h = sunAtT(Clock.t + q, s).dot(up); if (rising ? last < want && h >= want : last > want && h <= want) return Clock.t + q; last = h; } let b = 0, bh = -9; for (let q = 0.01; q < 1.01; q += 0.004) { const h = sunAtT(Clock.t + q, s).dot(up) * (want > 0 ? 1 : -1); if (h > bh) { bh = h; b = q; } } return Clock.t + b; } // where the sun never gets that high or low: its highest or lowest
/** run on to a time over a few seconds. then: what to do there */
export function runTo(t, secs, then) { Clock.to = { from: Clock.t, t, k: 0, secs, then, back: Clock.rate }; }
/** the hour of the day at a place, 0 to 24, from where the sun is */
export function hour(up) { const lo = Math.atan2(up.y, up.x), s = Math.atan2(sunDir.y, sunDir.x); return ((12 + (lo - s) * 24 / TAU) % 24 + 24) % 24; }
/** move everything by one step. S: the ship; view: { w, orbit } the world strike view looks at. comet: comet.js */
export function step(dt, S, view, comet) {
  const was = Clock.t; if (Clock.to) { const q = Clock.to; q.k = Math.min(1, q.k + dt / q.secs); const e = sstep(0, 1, q.k); Clock.t = q.from + (q.t - q.from) * e; if (q.nod !== undefined) Clock.nod = q.nod0 + (q.nod - q.nod0) * e; if (q.k >= 1) { Clock.to = null; if (q.then) q.then(); } } else Clock.t += dt * Clock.rate / 86400;
  const dT = Clock.t - was, w = S.at; if (dT || Clock.fresh !== 1) { Clock.fresh = 1; const d = turned(dT), a = turned(Clock.t), spin0 = MOON.spin; Clock.skyAngle = a; _a.copy(w.C);
    for (const q of WORLDS) if (q !== EARTH && q !== MOON && q !== COMET && !q.far) q.C.copy(q.C0).applyAxisAngle(Z, a); if (d) comet.turn(d);
    moonAt(Clock.t, Clock.nod, MOON.C); MOON.spin = Math.atan2(MOON.C.y, MOON.C.x) - MOON_LON; { let ds = MOON.spin - spin0; ds -= TAU * Math.round(ds / TAU); const mine = w === MOON ? ds : 0; // how the ship's own world has turned in here
      const free = S.landed ? 0 : w.star || w.far ? 1 : sstep(60, 400, S.alt), th = mine + (d - mine) * free; _b.copy(w.C).sub(_a); if (w !== COMET && !w.far) S.carried(w, _a, _b, th);
      if (view) view.orbit.yaw += d - (view.w === MOON ? ds : 0); } }
  // who stands in whose light
  const e = EARTH.light.uOcc.value, m = MOON.light.uOcc.value; e.set(MOON.C.x, MOON.C.y, MOON.C.z, MOON.state.phase === 'gone' ? 0 : MOON.R * 1.24); /* a touch larger than life: a shadow you can find */
  MOON.toLocal(EARTH.C, _c); m.set(_c.x, _c.y, _c.z, EARTH.state.phase === 'gone' ? 0 : EARTH.R / MOON.s); MOON.light.uRed.value.set(0.10, 0.026, 0.012); return dT; }
/** 0..1: how much of the sun is showing at a point (Earth-centred km) near world w */
export function share(w, p) { return w.light ? sunShare(w, w.toLocal(p, _a), w.sun) : 1; }
/* The sun and the Moon are drawn far larger than life in the sky. So that they cover each other when they truly do, the gap between them is stretched as they come close, and the Moon is drawn just larger than the sun */
export const meet = { k: 0, dir: new V3(), grow: 1 };
/** where the Moon is drawn from here (an offset in km to add), and how much larger */
export function meeting(sunSize, moonSize) { _a.subVectors(MOON.C, eye); const l = _a.length(); _a.divideScalar(l); const c = clamp(_a.dot(sunDir), -1, 1), d = Math.acos(c), here_ = (1 - sstep(4e4, 1.6e5, eye.length())) * sstep(6e4, 2e5, l); meet.k = here_ * Math.exp(-d / 0.22); if (meet.k < 0.002 || d < 1e-9) { meet.grow = 1; meet.dir.set(0, 0, 0); return meet; }
  const f = d + 0.12 * (1 - Math.exp(-d / 0.015)) * meet.k, axis = _b.crossVectors(sunDir, _a).normalize(); _c.copy(sunDir).applyAxisAngle(axis, f); meet.dir.copy(_c).sub(_a).multiplyScalar(l); meet.grow = 1 + (Math.max(1, sunSize * 1.13 / Math.max(moonSize, 1e-6)) - 1) * Math.min(1, meet.k * 1.25); return meet; }
void state; void Light; void _q; void SUN;
