/* What makes the pieces of a broken planet read as rock, not as slices of a ball.

   1. jagged(part): rock-smasher's fracture cuts with flat planes. Here every cut face is divided into small
      triangles and pushed about by the rock generator's own surface function (makeShape().radius, the lumps
      and roughness it gives a boulder). The push is a function of where the point sat in the planet, so the
      two sides of a break are jagged in the same way and still fit together until they part. The Earth's
      skin is left alone. Faces are flat shaded, so they come out chiselled.
   2. Debris: small boulders from generateRock, drawn instanced. Pieces shed them as they go and throw a burst
      of them when they hit each other or the core. */
import * as THREE from 'three';
import { R, MOBILE, V3, eye, LOG_PARS_V, LOG_V, LOG_PARS_F, LOG_F } from './world.js';
import { STRIDE, makeShape, generateRock } from './vendor/rock-smasher/js/rock.js';
import { ROCK_GLSL, tRock } from './pom.js';
import { Deform } from './deform.js';

const EDGE = MOBILE ? 0.12 : 0.085, FINE = MOBILE ? 0.045 : 0.03; // longest edge left on a face, in planet radii: whole ground, and ground whose depth changes along the edge
const AMP = 0.085, FREQ = 2.2;
const rough = [3, 57, 211].map(seed => makeShape({ form: 'boulder', seed, facets: 0, cut: 0, sharp: 1, lumps: 1, rough: 1, elong: 0, flat: 0 }).radius);
const OFF = [[0, 0, 0], [7.3, 1.9, 4.4], [2.6, 8.1, 5.7]];
const _s = { cut: 0, rim: 0, burn: 0, r: 0 };
/* One point of the planet, as it is at the end. A point is known by where it sat in the whole planet (x,y,z, in
   planet radii); everything else follows from that alone, so faces that share a point share its position:
   - ground that was dug away is gone: the point is lowered to the floor of the hole (the same record the terrain uses)
   - inside the planet, and on dug ground, the rock generator's surface field pushes it about. */
function makePoint(x, y, z) {
  let l = Math.hypot(x, y, z) || 1e-6; const ux = x / l, uy = y / l, uz = z / l; if (l > 0.99) l = 1; // on the surface: round, not the flat facets of the ball it was cut from
  Deform.sample(ux, uy, uz, _s); const cut = _s.cut / R, floor = Math.max(0.03, 1 - cut + _s.rim / R), top = l >= floor, r = l === 1 ? floor : Math.min(l, floor);
  const qx = ux * r, qy = uy * r, qz = uz * r, d = 1 - l; let w = Math.min(1, Math.max(0, d / 0.07)); w = w * w * (3 - 2 * w); let g = Math.min(1, cut / 0.06); w = Math.max(w * (1 - g), top ? g * 0.35 : w);
  const p = { x: ux * l, y: uy * l, z: uz * l, l, cut, burn: _s.burn, top, q: [qx, qy, qz], v: [qx, qy, qz] };
  if (w > 0) for (let i = 0; i < 3; i++) p.v[i] += AMP * w * (rough[i](qx * FREQ + OFF[i][0], qy * FREQ + OFF[i][1], qz * FREQ + OFF[i][2]) - 1);
  return p;
}
/** rock-smasher soup -> render arrays, positions in km about the piece's middle. Null if nothing is left of it. */
export function jagged(part) {
  const S = part.soup, seen = new Map(), key = v => Math.round(v * 8192);
  const point = (x, y, z) => { const k = key(x) + ',' + key(y) + ',' + key(z); let p = seen.get(k); if (!p) { p = makePoint(x, y, z); p.id = seen.size; seen.set(k, p); } return p; };
  const mids = new Map(), split = (a, b) => { // the middle of an edge if it needs one, else null. Decided by the edge alone, so both faces on it agree
    const k = a.id < b.id ? a.id * 1048576 + b.id : b.id * 1048576 + a.id; let m = mids.get(k); if (m !== undefined) return m;
    const L = Math.hypot(a.x - b.x, a.y - b.y, a.z - b.z); m = null;
    if (L > FINE) { const c = point((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2); if (L > EDGE) m = c;
      else if (a.l > 0.9 || b.l > 0.9) { const hi = Math.max(a.cut, b.cut, c.cut), lo = Math.min(a.cut, b.cut, c.cut); if (hi - lo > 0.012) m = c; } }
    if (m && (m === a || m === b)) m = null; mids.set(k, m); return m; };
  const out = [], len = (a, b) => (a.x - b.x) ** 2 + (a.y - b.y) ** 2 + (a.z - b.z) ** 2;
  const divide = (a, b, c, skin, depth) => {
    const ab = depth > 14 ? null : split(a, b), bc = depth > 14 ? null : split(b, c), ca = depth > 14 ? null : split(c, a), l1 = ab ? len(a, b) : -1, l2 = bc ? len(b, c) : -1, l3 = ca ? len(c, a) : -1, m = Math.max(l1, l2, l3);
    if (m < 0) { out.push(a, b, c, skin); return; }
    if (m === l1) { divide(a, ab, c, skin, depth + 1); divide(ab, b, c, skin, depth + 1); }
    else if (m === l2) { divide(a, b, bc, skin, depth + 1); divide(a, bc, c, skin, depth + 1); }
    else { divide(a, b, ca, skin, depth + 1); divide(ca, b, c, skin, depth + 1); } };
  for (let t = 0; t < part.nTri; t++) { const o = t * 3 * STRIDE, v = k => { const p = o + k * STRIDE; return point(S[p + 9], S[p + 10], S[p + 11]); }, skin = !(S[o + 8] >= 0.5 && S[o + STRIDE + 8] >= 0.5 && S[o + 2 * STRIDE + 8] >= 0.5); divide(v(0), v(1), v(2), skin, 0); }
  const n0 = out.length / 4 * 3; let pos = new Float32Array(n0 * 3), nrm = new Float32Array(n0 * 3), q = new Float32Array(n0 * 3), skin = new Float32Array(n0), burn = new Float32Array(n0), n = 0, vol = 0;
  for (let i = 0; i < out.length; i += 4) { const T = [out[i], out[i + 1], out[i + 2]], isSkin = out[i + 3], [a, b, d] = [T[0].v, T[1].v, T[2].v];
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2]; let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz); if (l < 1e-8) continue; // flattened away when the ground above it went
    vol += (a[0] * nx + a[1] * ny + a[2] * nz) / 6; nx /= l; ny /= l; nz /= l;
    for (const p of T) { pos.set(p.v, n * 3); q.set(p.q, n * 3); const smooth = isSkin && p.cut < 0.0008; if (smooth) nrm.set([p.x / p.l, p.y / p.l, p.z / p.l], n * 3); else nrm.set([nx, ny, nz], n * 3);
      skin[n] = isSkin ? 1 + p.cut : 0; burn[n] = p.burn; n++; } }
  if (n < 12 || Math.abs(vol) < 2e-5) return null;
  pos = pos.slice(0, n * 3); nrm = nrm.slice(0, n * 3); q = q.slice(0, n * 3); skin = skin.slice(0, n); burn = burn.slice(0, n);
  const c = new V3(), rest = new V3(); for (let v = 0; v < n; v++) { c.x += pos[v * 3]; c.y += pos[v * 3 + 1]; c.z += pos[v * 3 + 2]; rest.x += q[v * 3]; rest.y += q[v * 3 + 1]; rest.z += q[v * 3 + 2]; }
  c.divideScalar(n); rest.divideScalar(n);
  let rad = 0; for (let v = 0; v < n; v++) { const x = (pos[v * 3] - c.x) * R, y = (pos[v * 3 + 1] - c.y) * R, z = (pos[v * 3 + 2] - c.z) * R; pos[v * 3] = x; pos[v * 3 + 1] = y; pos[v * 3 + 2] = z; rad = Math.max(rad, x * x + y * y + z * z); }
  return { nv: n, pos, nrm, q, skin, burn, c, rest, rad: Math.sqrt(rad) };
}
/** Bite a small piece out of a chunk: points near `at` (km, chunk space) move inwards by up to `depth`, each by a
    different amount, so it is left ragged. The amount follows from the position, so faces stay joined. */
export function dent(P, at, rr, depth) {
  const { pos, nv } = P, A = P.m.geometry.attributes, nrm = A.normal.array, skin = A.aSkin.array, l = at.length() || 1, ix = at.x / l, iy = at.y / l, iz = at.z / l, r2 = rr * rr; let any = false, sk = false;
  for (let v = 0; v < nv; v += 3) { let hit = false;
    for (let k = 0; k < 3; k++) { const o = (v + k) * 3, x = pos[o], y = pos[o + 1], z = pos[o + 2], d = (x - at.x) ** 2 + (y - at.y) ** 2 + (z - at.z) ** 2; if (d >= r2) continue;
      const h = Math.sin(x * 12.9898 + y * 78.233 + z * 37.719) * 43758.5453, f = depth * (1 - d / r2) * (0.35 + 0.95 * (h - Math.floor(h))); pos[o] -= ix * f; pos[o + 1] -= iy * f; pos[o + 2] -= iz * f; hit = true; if (skin[v + k] >= 1) { skin[v + k] += f / R; sk = true; } }
    if (!hit) continue; any = true; const o = v * 3, ux = pos[o + 3] - pos[o], uy = pos[o + 4] - pos[o + 1], uz = pos[o + 5] - pos[o + 2], vx = pos[o + 6] - pos[o], vy = pos[o + 7] - pos[o + 1], vz = pos[o + 8] - pos[o + 2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, m = Math.hypot(nx, ny, nz) || 1; for (let k = 0; k < 9; k += 3) { nrm[o + k] = nx / m; nrm[o + k + 1] = ny / m; nrm[o + k + 2] = nz / m; } }
  if (any) { A.position.needsUpdate = A.normal.needsUpdate = true; if (sk) A.aSkin.needsUpdate = true; }
  return any;
}
/** Does a ball of radius r at p (km, chunk space) touch the chunk's triangles? Gives the nearest point on them, or null. */
export function ballHitsMesh(P, p, r, out) {
  const { pos, nv } = P; let best = r * r, found = false;
  for (let o = 0; o < nv * 3; o += 9) { _ta.fromArray(pos, o); if (_ta.distanceToSquared(p) > (r + 2600) ** 2) continue; _tri.set(_ta, _tb.fromArray(pos, o + 3), _tc.fromArray(pos, o + 6)); _tri.closestPointToPoint(p, _tp); const d = _tp.distanceToSquared(p); if (d < best) { best = d; out.copy(_tp); found = true; } }
  return found ? out : null;
}
/** where a ray (chunk space) first meets the chunk's triangles, as a distance, or Infinity */
export function rayHitsMesh(P, ray) { const { pos, nv } = P; let best = Infinity; for (let o = 0; o < nv * 3; o += 9) { if (ray.intersectTriangle(_ta.fromArray(pos, o), _tb.fromArray(pos, o + 3), _tc.fromArray(pos, o + 6), false, _tp)) best = Math.min(best, _tp.distanceTo(ray.origin)); } return best; }
const _ta = new V3(), _tb = new V3(), _tc = new V3(), _tp = new V3(), _tri = new THREE.Triangle();

/* ---------- dust: soft puffs that swell, thin out and vanish ---------- */
const DN = MOBILE ? 260 : 500;
export class Dust {
  constructor(group, sun) { this.group = group; this.i = 0; this.p = new Float32Array(DN * 3); this.w = new Float32Array(DN * 3); this.v = new Float32Array(DN * 3); this.a = new Float32Array(DN * 3); this.age = new Float32Array(DN).fill(9); this.sz = new Float32Array(DN);
    const g = this.g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(this.p, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('aA', new THREE.BufferAttribute(this.a, 3).setUsage(THREE.DynamicDrawUsage)); // size, opacity, seed
    this.m = new THREE.Points(g, new THREE.ShaderMaterial({ uniforms: { uSun: { value: sun.value }, uPx: { value: 900 } }, transparent: true, depthWrite: false,
      vertexShader: LOG_PARS_V + `attribute vec3 aA; uniform float uPx; varying vec2 vK; void main(){ vK=aA.yz; vec4 mv=modelViewMatrix*vec4(position,1.0); gl_Position=projectionMatrix*mv; gl_PointSize=aA.y>0.0 ? clamp(aA.x*uPx/max(-mv.z,1.0),0.0,220.0) : 0.0; ` + LOG_V + `}`,
      fragmentShader: LOG_PARS_F + `varying vec2 vK; float h(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5); } float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
void main(){ ` + LOG_F + ` vec2 c=gl_PointCoord*2.0-1.0; float n=vn(c*2.6+vK.y*40.0)*0.6+vn(c*6.0+vK.y*70.0)*0.4, a=smoothstep(1.0,0.15,length(c)+(n-0.5)*0.7)*vK.x; if(a<0.004) discard; gl_FragColor=vec4(mix(vec3(0.09,0.075,0.064),vec3(0.40,0.34,0.29),n),a); }` }));
    this.m.frustumCulled = false; this.m.renderOrder = 7; group.add(this.m); }
  puff(pos, vel, size) { const i = this.i; this.i = (i + 1) % DN; this.w.set([pos.x, pos.y, pos.z], i * 3); this.v.set([vel.x, vel.y, vel.z], i * 3); this.age[i] = 0; this.sz[i] = size; this.a[i * 3 + 2] = Math.random(); }
  update(dt) { const { w, v, p, a, age, sz } = this; for (let i = 0; i < DN; i++) { const o = i * 3; if (age[i] >= 1) { a[o + 1] = 0; continue; } age[i] += dt / 2.4; const t = Math.min(1, age[i]); for (let k = 0; k < 3; k++) w[o + k] += v[o + k] * dt; p[o] = w[o] - eye.x; p[o + 1] = w[o + 1] - eye.y; p[o + 2] = w[o + 2] - eye.z; a[o] = sz[i] * (1 + 2.6 * Math.sqrt(t)); a[o + 1] = 0.62 * (1 - t) * (1 - t) * Math.min(1, t * 12); }
    this.g.attributes.position.needsUpdate = this.g.attributes.aA.needsUpdate = true; }
  dispose() { this.group.remove(this.m); this.g.dispose(); this.m.material.dispose(); }
}

/* ---------- debris ---------- */
const KIND = [5, 5, 5, 5, 7, 7, 7, 6, 6, 4, 4, 1, 1, 0, 0, 2, 3]; // mostly basalt and gabbro, some breccia, obsidian and lava, now and then iron or gold
const CAP0 = MOBILE ? 320 : 640, KINDS = 4;
const mat = new THREE.ShaderMaterial({ uniforms: { tRock, uSun: { value: new V3(1, 0, 0) } },
  vertexShader: LOG_PARS_V + `attribute float aHeat, aKind; uniform vec3 uSun; varying vec3 vO, vNo, vVo, vLo; varying float vHeat, vKind;
void main(){ vO=position+aKind*3.7; vNo=normal; vHeat=aHeat; vKind=aKind; mat4 M=modelMatrix*instanceMatrix; mat3 M3=mat3(M); vVo=(cameraPosition-(M*vec4(position,1.0)).xyz)*M3; vLo=uSun*M3; gl_Position=projectionMatrix*viewMatrix*M*vec4(position,1.0); ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + ROCK_GLSL + `varying vec3 vO, vNo, vVo, vLo; varying float vHeat, vKind;
void main(){ ` + LOG_F + ` vec3 Vo=normalize(vVo), Lo=normalize(vLo); float layer=floor(vKind+0.5); Rk rk=rkMat(vO,normalize(vNo),Vo,Lo,layer,0.7,0.075);
  gl_FragColor=vec4(rockLit(rk,Vo,Lo,layer,clamp(0.3+vHeat,0.0,1.0),0.1)+vec3(1.6,0.4,0.05)*vHeat*(1.0-rk.h)*step(1.5,layer),1.0); gl_FragColor.a=1.0+gEm+0.8*vHeat; }` });
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new V3(), _sc = new V3();
export class Debris {
  constructor(group, tGround, sun, CAP = CAP0) {
    const PER = CAP / KINDS; this.cap = CAP; this.life = new Float32Array(CAP).fill(1e9); this.onEnd = null; // onEnd(i): a crumb has worn away
    mat.uniforms.uSun = sun; this.group = group; this.next = 0; this.live = 0;
    this.p = new Float32Array(CAP * 3); this.v = new Float32Array(CAP * 3); this.ax = new Float32Array(CAP * 3); this.ang = new Float32Array(CAP); this.w = new Float32Array(CAP); this.size = new Float32Array(CAP); this.heat = new Float32Array(CAP);
    this.meshes = [];
    for (let k = 0; k < KINDS; k++) { const g = generateRock({ form: 'boulder', curve: 1, seed: 301 + k * 53, size: 2, detail: MOBILE ? 7 : 9, facets: 9 + k * 2, cut: 0.6, sharp: 0.8, lumps: 0.5, rough: 0.5, elong: 0.1 + 0.15 * k, flat: 0.1 * k });
      const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.BufferAttribute(g.position, 3)); b.setAttribute('normal', new THREE.BufferAttribute(g.normal, 3)); b.setIndex(new THREE.BufferAttribute(g.index, 1));
      const heat = new THREE.InstancedBufferAttribute(new Float32Array(PER), 1); heat.setUsage(THREE.DynamicDrawUsage); b.setAttribute('aHeat', heat);
      const kind = new THREE.InstancedBufferAttribute(Float32Array.from({ length: PER }, () => KIND[(Math.random() * KIND.length) | 0]), 1); b.setAttribute('aKind', kind); // which rock-smasher material each one is
      const m = new THREE.InstancedMesh(b, mat, PER); m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.count = PER; group.add(m); this.meshes.push(m); }
  }
  /** pos and vel in world km and km/s */
  spawn(pos, vel, size, heat = 0, life = 1e9) { const CAP = this.cap, i = this.next; this.next = (i + 1) % CAP; this.live = Math.min(CAP, this.live + 1); this.life[i] = life;
    this.p.set([pos.x, pos.y, pos.z], i * 3); this.v.set([vel.x, vel.y, vel.z], i * 3); _p.randomDirection(); this.ax.set([_p.x, _p.y, _p.z], i * 3); this.ang[i] = Math.random() * 6; this.w[i] = 0.2 + Math.random() * 1.6; this.size[i] = size; this.heat[i] = heat; }
  update(dt, GM, coreR) {
    const { p, v, ax, ang, w, size, heat, life } = this, ground = typeof coreR === 'function'; // coreR: a radius, or a function giving the ground's radius along a direction
    for (let i = 0; i < this.cap; i++) { const o = i * 3, k = i % KINDS, j = (i / KINDS) | 0, m = this.meshes[k];
      if (size[i] > 0) { const x = p[o], y = p[o + 1], z = p[o + 2], r2 = x * x + y * y + z * z, r = Math.sqrt(r2);
        if (life[i] < 1e8 && (life[i] -= dt) <= 0) { if (this.onEnd) this.onEnd(i); size[i] = 0; }
        else if (ground ? r < R * 1.01 && r < coreR(x / r, y / r, z / r) : r < coreR) size[i] = 0; // back on the ground, or swallowed by the core
        else { const g = -GM / (r2 * r) * dt; v[o] += x * g; v[o + 1] += y * g; v[o + 2] += z * g; p[o] += v[o] * dt; p[o + 1] += v[o + 1] * dt; p[o + 2] += v[o + 2] * dt; ang[i] += w[i] * dt; heat[i] = Math.max(0, heat[i] - dt * 0.12); } }
      _q.setFromAxisAngle(_p.set(ax[o], ax[o + 1], ax[o + 2]), ang[i]); _m.compose(_p.set(p[o] - eye.x, p[o + 1] - eye.y, p[o + 2] - eye.z), _q, _sc.setScalar(size[i] * (life[i] < 0.5 ? life[i] * 2 : 1)));
      m.setMatrixAt(j, _m); m.geometry.attributes.aHeat.array[j] = heat[i]; }
    for (const m of this.meshes) { m.instanceMatrix.needsUpdate = true; m.geometry.attributes.aHeat.needsUpdate = true; }
  }
  dispose() { for (const m of this.meshes) { this.group.remove(m); m.geometry.dispose(); } this.meshes = []; }
}
