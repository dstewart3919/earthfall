/* The worlds. Each has its own damage record, fire, lava, sea, ground, weapons and end, all made by the same code (deform.js, fire.js,
   terrain.js, destroy.js), so whatever can be done to the Earth can be done to the Moon, and each keeps its own damage.

   Every world works in its own units: its middle is 0,0,0 and its radius is always R (6371). A smaller world is the same
   thing drawn at a smaller scale: `s` is its true size over the Earth's and `C` is where it is (km, Earth-centred).
   `eye` is the camera seen from inside those units. For the Earth s = 1 and C = 0, so its units are kilometres.
   A new planet is one more makeWorld() call with its maps. */
import { R, V3, state, eye, sunDir, sunPos, SUN_DIST, SUN_AT, SUN_KM, AU, sstep, llToDir, HOME, HEIGHT_EXAG } from './world.js';
import { Group } from 'three';
import { makeDeform } from './deform.js';
import { makeFire } from './fire.js';
import { Weather } from './weather.js';
import { makeLava } from './lava.js';
import { makeWaves } from './waves.js';
import { makeSea } from './sea.js';
import { makeTerrain } from './terrain.js';
import { makeLight } from './light.js';

const ZED = new V3(0, 0, 1);
const NOAIR = { hit() {}, clear() {} }; // weather for a world without any
/* A world starts as a light shell: a name, a place, and its damage and fire records. Its ground, weapons, lava and sea, and the maps they need,
   are only made when it is wanted (raise): the Earth at the start, the Moon soon after, the others when you set off for them. Until then, and
   from very far away, it is a small lit ball in the sky (orbs.js). */
let ctx = null; export const setup = c => { ctx = c; }; // { renderer, scene, end(B), warm(B) }: given by main.js
function makeWorld(o) {
  const B = { name: o.name, title: o.title, the: o.the, air: o.air || null, sky: o.sky, from: o.from, au: o.au || 1, gas: !!o.gas, small: !!o.small, rings: o.rings || null, floor: o.gas ? 1.5 : 0, s: o.s, C: o.C, top: o.top, first: !!o.first, airless: !!o.airless, home: o.home, awake: false, coming: null, Deform: makeDeform(), Fire: makeFire(o.airless), Weather: o.airless ? NOAIR : Weather };
  B.R = R * o.s; // true radius, km
  B.light = makeLight(); B.spin = 0; B.sun = o.turns ? sunDir.clone() : sunDir; // spin: how far it has turned in here, radians (only the Moon does: clock.js). sun: towards the sun, seen from its own ground
  if (o.first) { B.state = state; B.eye = eye; }
  else { B.eye = new V3(); B.state = Object.create(state, { integ: { value: 1, writable: true }, phase: { value: 'alive', writable: true }, crack: { value: 0, writable: true }, atmoK: { value: 1, writable: true }, shake: { get: () => state.shake, set: v => { state.shake = v; } } }); } // the clock and the shaking are shared, the rest is its own
  B.toLocal = (p, out) => { out.copy(p).sub(B.C).divideScalar(B.s); return B.spin ? out.applyAxisAngle(ZED, -B.spin) : out; }; B.toWorld = (p, out) => { out.copy(p).multiplyScalar(B.s); if (B.spin) out.applyAxisAngle(ZED, B.spin); return out.add(B.C); };
  B.inw = v => (B.spin ? v.clone().applyAxisAngle(ZED, -B.spin) : v); B.outw = v => (B.spin ? v.clone().applyAxisAngle(ZED, B.spin) : v); // a direction, into its own frame and out of it
  B.setEye = p => { B.eye.copy(p); if (!o.first) B.toWorld(p, eye); };
  B.track = () => { if (!o.first) B.toLocal(eye, B.eye); if (o.turns) B.sun.copy(sunDir).applyAxisAngle(ZED, -B.spin); }; // call when the camera has moved
  B.Waves = makeWaves(); B.ground = B.end = B.Lava = B.Sea = null; const _l = new V3();
  B.groundAt = up => (B.awake ? B.ground.groundAt(up) * B.s : 0); // true km above the sphere
  B.altitude = p => (B.state.phase === 'gone' || !B.awake ? p.distanceTo(B.C) - (B.awake ? 0 : B.R) : B.ground.altitude(B.toLocal(p, _l)) * B.s); // of a point in space, true km
  /** make the world itself. Safe to call again: gives the same promise until it is there, and tries again if the maps could not be fetched */
  B.raise = (tick = () => {}) => B.coming || (B.coming = (async () => { B.Lava = makeLava(B); B.Sea = makeSea(B); B.ground = makeTerrain(B, o); const got = await B.ground.init(tick, ctx.renderer); B.end = ctx.end(B); ctx.scene.add(B.ground.group, B.end.group); if (B.ground.extra) ctx.scene.add(B.ground.extra); B.track(); B.awake = true; if (!o.first) await ctx.warm(B); return got; })().catch(e => { B.coming = null; if (!B.awake) B.ground = B.end = null; throw e; }));
  return B;
}
export const EARTH = makeWorld({ name: 'earth', title: 'Earth', s: 1, C: new V3(), top: 14, first: true, home: llToDir(HOME.lat, HOME.lon), the: 'the Earth', sky: 0.0085,
  air: { R: [5.8e-3, 13.5e-3, 33.1e-3], M: [4.0e-3, 4.0e-3, 4.0e-3], Mc: [1, 1, 1], H: [8, 1.2], clouds: 1, base: -1.5, km: 110, ozone: 1, ms: [0.055, 0.085, 0.14], low: 'Troposphere' } });
// 384,400 km away, up in New York's evening sky, its near side turned to the Earth (the maps are rolled to suit). Home there: the Sea of Tranquility
const MOON_LON = -29;
export const MOON = makeWorld({ turns: true, name: 'moon', title: 'Moon', s: 1737.4 / R, C: llToDir(0, MOON_LON).multiplyScalar(384400), top: 11.5 * HEIGHT_EXAG / (1737.4 / R), airless: true, share: () => EARTH.ground, home: llToDir(0.67, MOON_LON + 180 + 23.47), the: 'the Moon', sky: 0.021 });
/* Mars at its average distance, 225 million km. Colour: Solar System Scope's map (CC BY 4.0). Heights: NASA's laser altimeter (MOLA). It has air: thin, full of dust,
   butterscotch by day. Home there: the rim of Valles Marineris. air.R, M: how strongly a km of its own units scatters and dims light (gas, dust), Mc: the dust's colour, H: how high each reaches */
export const MARS = makeWorld({ name: 'mars', title: 'Mars', s: 3389.5 / R, C: llToDir(38, -38).multiplyScalar(2.25e8), top: 21.3 * HEIGHT_EXAG / (3389.5 / R), airless: true, dusty: true, share: () => EARTH.ground, home: llToDir(-6.6, -73.5), the: 'Mars', au: 1.52, sky: 0.0085,
  maps: { color: 'assets/mars_color.webp', elev: 'assets/mars_elev.png', key: 'mars' }, relief: { lo: -8.5, span: 30, pits: 0.66, deep: 0.55 },
  air: { R: [0.5e-3, 0.55e-3, 0.6e-3], M: [5.2e-3, 5.8e-3, 7.0e-3], Mc: [1.0, 0.66, 0.40], H: [20.8, 19], clouds: 0, base: -26, km: 80, ms: [0.10, 0.062, 0.036], low: 'Thin air' } });
/* The other planets, at their average distance from the Earth and true size. Directions are chosen so that they spread across New York's evening sky.
   Colour maps: Solar System Scope (CC BY 4.0). There are no height maps in the game for Mercury and Venus: their hills are estimated from the brightness
   of the maps, plus craters. The giants have no ground at all: what you reach is the top of their clouds, and the ship floats there. au: distance from the sun */
const share = () => EARTH.ground, at = (lat, lon, km) => llToDir(lat, lon).multiplyScalar(km), size = km => km / R;
export const MERCURY = makeWorld({ name: 'mercury', title: 'Mercury', the: 'Mercury', s: size(2439.7), C: at(5, -108, 1.55e8), top: 14, airless: true, tone: 0.5, share, au: 0.39, sky: 0.0045, home: llToDir(-10, -118),
  maps: { color: 'assets/mercury_color.webp', elev: 'assets/mercury_elev.png', key: 'mercury' }, relief: { lo: -3.5, span: 7, pits: 0.3, deep: 1 } });
export const VENUS = makeWorld({ name: 'venus', title: 'Venus', the: 'Venus', s: size(6051.8), C: at(16, -92, 1.7e8), top: 20, airless: true, dusty: true, hazy: true, share, au: 0.72, sky: 0.0075, home: llToDir(2, -128),
  maps: { color: 'assets/venus_color.webp', elev: 'assets/venus_elev.png', key: 'venus' }, relief: { lo: -1.5, span: 9, pits: 0.93, deep: 0.5 },
  air: { R: [1.5e-3, 2.2e-3, 3.4e-3], M: [7e-3, 9e-3, 14e-3], Mc: [1.0, 0.62, 0.28], H: [16.7, 15], clouds: 0, base: -4, km: 160, ms: [0.075, 0.040, 0.014], shell: { map: 'assets/venus_clouds.webp', h: 62, k: 0.985 }, low: 'Under the clouds' } });
const giant = (o, air) => makeWorld({ airless: true, gas: true, share, top: 6, relief: { gas: true }, ...o, maps: { color: o.map, key: o.name }, air: { R: [0.4e-3, 0.7e-3, 1.4e-3], clouds: 0, base: -3, km: 700, low: 'In the haze', ...air } });
export const JUPITER = giant({ name: 'jupiter', title: 'Jupiter', the: 'Jupiter', s: size(69911), C: at(27, -52, 7.8e8), au: 5.2, sky: 0.011, map: 'assets/jupiter_color.webp', home: llToDir(11, -122), from: llToDir(-12, -80) }, { M: [0.7e-2, 0.9e-2, 1.2e-2], Mc: [1.0, 0.86, 0.70], H: [5, 3.4], ms: [0.10, 0.09, 0.075] });
export const SATURN = giant({ name: 'saturn', title: 'Saturn', the: 'Saturn', s: size(58232), C: at(20, -16, 1.43e9), au: 9.5, sky: 0.0085, map: 'assets/saturn_color.webp', home: llToDir(24, -126), from: llToDir(24, -70), rings: { map: 'assets/saturn_ring.png', r0: 1.239, r1: 2.27 } }, { M: [0.9e-2, 1.05e-2, 1.4e-2], Mc: [1.0, 0.88, 0.66], H: [6, 4.4], ms: [0.11, 0.095, 0.07] });
export const URANUS = giant({ name: 'uranus', title: 'Uranus', the: 'Uranus', s: size(25362), C: at(48, 4, 2.87e9), au: 19.2, sky: 0.0045, map: 'assets/uranus_color.webp', home: llToDir(12, -120), from: llToDir(10, -80) }, { R: [0.8e-3, 2.6e-3, 3.6e-3], M: [0.8e-2, 0.8e-2, 0.85e-2], Mc: [0.66, 0.95, 1.0], H: [7, 5.4], ms: [0.055, 0.10, 0.11], km: 400 });
export const NEPTUNE = giant({ name: 'neptune', title: 'Neptune', the: 'Neptune', s: size(24622), C: at(8, -4, 4.5e9), au: 30, sky: 0.0042, map: 'assets/neptune_color.webp', home: llToDir(-14, -122), from: llToDir(-8, -84) }, { R: [0.6e-3, 1.8e-3, 4.6e-3], M: [0.8e-2, 0.85e-2, 1.0e-2], Mc: [0.45, 0.68, 1.0], H: [7, 5.2], ms: [0.03, 0.06, 0.13], km: 400 });
/* The comet: a nucleus 120 km across (as big as the biggest known), two lobes grown together. It is the one world that moves (comet.js). small: too small to be drawn as a ball from afar */
export const COMET = makeWorld({ name: 'comet', title: 'Comet', the: 'the comet', s: size(60), C: at(56, -112, 0.95e8), top: 6100, airless: true, small: true, tone: 0.45, share, sky: 0, home: llToDir(10, -150), from: llToDir(10, -120),
  maps: { color: 'assets/comet_color.webp', elev: 'assets/comet_elev.png', key: 'comet' }, relief: { lo: 0, span: 36.5, pits: 0.35, deep: 0.9 } });
/* The sun is a place too, but has no ground to dig and no weapons work on it: it draws itself (sun.js), and here it only answers the questions every world is asked.
   The ship floats 600 km over its surface at the lowest */
const nothing = () => {}, none = () => null;
const bodiless = (o, floor, high) => { const B = { small: false, air: null, rings: null, airless: true, first: false, au: 1, sky: 0, top: 0, awake: true, coming: null, G: 1, floor, eye: new V3(), spin: 0, sun: sunDir, light: makeLight(), inw: v => v, outw: v => v, s: o.R / R,
  state: Object.create(state, { integ: { value: 1, writable: true }, phase: { value: 'alive', writable: true }, crack: { value: 0, writable: true }, atmoK: { value: 1, writable: true }, shake: { get: () => state.shake, set: v => { state.shake = v; } } }), Deform: makeDeform(), Fire: makeFire(true), Weather: NOAIR, Waves: makeWaves(), Lava: { update: nothing, hit: nothing, clear: nothing }, Sea: { update: nothing, hit: nothing, clear: nothing }, raise: async () => true, groundAt: () => 0,
  ground: { group: new Group(), stats: { patches: 0, building: 0 }, update: nothing, settle: nothing, ready: () => true, groundAt: () => 0, altitude: p => p.length() - R, isSea: () => false }, end: { group: new Group(), orbit: { dist: R * 3 }, Weapons: { laser: nothing }, update: nothing, showShip: nothing, startOrbitFrom: nothing, cameraUpdate: nothing, pick: none, pickPiece: none, rebuild: nothing, cometHit: nothing }, ...o };
  B.toLocal = (p, out) => out.copy(p).sub(B.C).divideScalar(B.s); B.toWorld = (p, out) => out.copy(p).multiplyScalar(B.s).add(B.C); B.track = () => B.toLocal(eye, B.eye); B.setEye = p => B.toWorld(p, eye); B.altitude = high || (p => p.distanceTo(B.C) - B.R * B.G); return B; };
/** G: how many times its size it is now (star.js) */
export const SUN = bodiless({ name: 'sun', title: 'Sun', the: 'the sun', star: true, gas: true, R: SUN_KM, C: SUN_AT, home: llToDir(4, 34), from: llToDir(4, 34) }, 600);
/* The nebula (nebula.js). far: in another part of the galaxy, so it can only be jumped to. Where it stands in here means nothing; the panel says how far such places are. Speed there is that of deep space */
export const NEBULA = bodiless({ name: 'nebula', title: 'Nebula', the: 'the nebula', far: true, gas: true, R: 1.6e7, C: new V3(3.1e11, 2.2e11, 1.2e11), home: new V3(0.62, -0.66, 0.42).normalize(), from: new V3(0.62, -0.66, 0.42).normalize() }, 1, () => 6.1e6);
export const WORLDS = [EARTH, MOON, MARS, MERCURY, VENUS, JUPITER, SATURN, URANUS, NEPTUNE, COMET, SUN, NEBULA];
/** set by comet.js while it carries the ship: the world the ship counts as being at */
export const hold = { w: null };
/** the ones that have been made */
export const up = () => WORLDS.filter(w => w.awake && !w.star && !w.far);
/** How the sun is seen from here. dist: how far off it looks (km from its middle), scale: how much larger it is then drawn. In the sky it is nine times larger than life, or it would be a dot;
    from 48 million km in that eases off, and within 2.6 million km everything is true. It only ever grows as you come nearer */
export const sunView = { dir: new V3(), dist: AU, scale: 1, size: 0.041 };
export const sunSwell = d => Math.max(1, Math.min(8.9, Math.pow(d / 2.6e6, 0.75)));
const _sA = new V3();
/** which way it lies, and where to draw it. Near a planet all light comes from one fixed direction (sunDir), so days and nights stay put; out in space, close to the sun, it is where it truly is */
export function placeSun(at = null) { if (eye.distanceTo(NEBULA.C) < NEBULA.R * 6) { sunDir.set(0.02, 0.05, 0.02).multiplyScalar(NEBULA.R).add(NEBULA.C).sub(eye).normalize(); sunPos.copy(eye).addScaledVector(sunDir, SUN_DIST); sunView.dist = 1e12; sunView.scale = 1e-6; sunView.size = 1e-6; return; } /* there, the light comes from the young stars in the middle */
  _sA.subVectors(SUN_AT, eye); const d = _sA.length(); let k = 1; for (const q of WORLDS) if (q !== MOON && q !== COMET && !q.star && !q.far) k = Math.min(k, sstep(4e6, 3e7, eye.distanceTo(q.C))); k *= 1 - sstep(4.8e7, 1.0e8, d); const own = at === SUN; if (own) k = 1; if (k > 0) sunDir.lerp(_sA.divideScalar(d), k).normalize();
  const D = d < 4.8e7 || (own && d < 4e8) ? d : SUN_DIST * d / AU; sunPos.copy(eye).addScaledVector(sunDir, D); sunView.dir.copy(sunDir); { const w = sunSwell(d), G = SUN.G; sunView.dist = d / (G >= 1 ? Math.max(w, G) : w * G); } sunView.scale = D / sunView.dist; sunView.size = SUN_KM / sunView.dist; }
/** the world a point is at: the one whose surface is nearest, counted in its own radii */
export function worldAt(p) { if (hold.w) return hold.w; let best = EARTH, d = 1e30; for (const w of WORLDS) { const q = p.distanceTo(w.C) / w.R; if ((w.star && q > 12) || (w.far && q > 6)) continue; /* so large that it would claim half of space */ if (q < d) { d = q; best = w; } } return best; }
