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

const EDGE = MOBILE ? 0.16 : 0.105, EDGE2 = EDGE * EDGE; // longest edge left on a cut face, in planet radii
const AMP = 0.085, FREQ = 2.2;
const rough = [3, 57, 211].map(seed => makeShape({ form: 'boulder', seed, facets: 0, cut: 0, sharp: 1, lumps: 1, rough: 1, elong: 0, flat: 0 }).radius);
const OFF = [[0, 0, 0], [7.3, 1.9, 4.4], [2.6, 8.1, 5.7]];
function push(v) { // v = [x,y,z, qx,qy,qz]: move the point by the rock field at its rest position q
  const x = v[3], y = v[4], z = v[5], d = 1 - Math.hypot(x, y, z); let w = Math.min(1, Math.max(0, d / 0.07)); w = w * w * (3 - 2 * w); // nothing at the surface, so the skin stays sealed
  if (w <= 0) return;
  for (let i = 0; i < 3; i++) v[i] += AMP * w * (rough[i](x * FREQ + OFF[i][0], y * FREQ + OFF[i][1], z * FREQ + OFF[i][2]) - 1);
}
const mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2, (a[3] + b[3]) / 2, (a[4] + b[4]) / 2, (a[5] + b[5]) / 2];
const d2 = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2;
// An edge is halved if and only if it is longer than EDGE, whichever triangle it belongs to, so neighbours stay joined.
function divide(a, b, c, out, depth) {
  const ab = d2(a, b), bc = d2(b, c), ca = d2(c, a), m = Math.max(ab, bc, ca);
  if (m <= EDGE2 || depth > 12) { out.push(a, b, c); return; }
  if (m === ab) { const h = mid(a, b); divide(a, h, c, out, depth + 1); divide(h, b, c, out, depth + 1); }
  else if (m === bc) { const h = mid(b, c); divide(a, b, h, out, depth + 1); divide(a, h, c, out, depth + 1); }
  else { const h = mid(c, a); divide(a, b, h, out, depth + 1); divide(h, b, c, out, depth + 1); }
}
/** rock-smasher soup -> render arrays, positions in km about the piece's middle */
export function jagged(part) {
  const S = part.soup, cut = [], skinTris = [];
  for (let t = 0; t < part.nTri; t++) { const o = t * 3 * STRIDE;
    if (S[o + 8] >= 0.5 && S[o + STRIDE + 8] >= 0.5 && S[o + 2 * STRIDE + 8] >= 0.5) { const v = k => { const p = o + k * STRIDE; return [S[p], S[p + 1], S[p + 2], S[p + 9], S[p + 10], S[p + 11]]; }; divide(v(0), v(1), v(2), cut, 0); }
    else skinTris.push(t); }
  const seen = new Map(); // a point shared by many triangles is pushed once
  for (let i = 0; i < cut.length; i++) { const v = cut[i], key = Math.round(v[3] * 4096) + ',' + Math.round(v[4] * 4096) + ',' + Math.round(v[5] * 4096); let p = seen.get(key); if (!p) { p = v.slice(); push(p); seen.set(key, p); } cut[i] = p; }
  const nv = skinTris.length * 3 + cut.length, pos = new Float32Array(nv * 3), nrm = new Float32Array(nv * 3), q = new Float32Array(nv * 3), skin = new Float32Array(nv);
  let n = 0; const c = new V3(), rest = new V3();
  for (const t of skinTris) for (let k = 0; k < 3; k++) { const p = (t * 3 + k) * STRIDE; pos.set([S[p], S[p + 1], S[p + 2]], n * 3); nrm.set([S[p + 3], S[p + 4], S[p + 5]], n * 3); q.set([S[p + 9], S[p + 10], S[p + 11]], n * 3); skin[n] = S[p + 8] < 0.5 ? 1 : 0; n++; }
  for (let i = 0; i < cut.length; i += 3) { const a = cut[i], b = cut[i + 1], d = cut[i + 2];
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    for (const v of [a, b, d]) { pos.set([v[0], v[1], v[2]], n * 3); nrm.set([nx, ny, nz], n * 3); q.set([v[3], v[4], v[5]], n * 3); n++; } }
  for (let v = 0; v < nv; v++) { c.x += pos[v * 3]; c.y += pos[v * 3 + 1]; c.z += pos[v * 3 + 2]; rest.x += q[v * 3]; rest.y += q[v * 3 + 1]; rest.z += q[v * 3 + 2]; }
  c.divideScalar(nv || 1); rest.divideScalar(nv || 1);
  let rad = 0; for (let v = 0; v < nv; v++) { const x = (pos[v * 3] - c.x) * R, y = (pos[v * 3 + 1] - c.y) * R, z = (pos[v * 3 + 2] - c.z) * R; pos[v * 3] = x; pos[v * 3 + 1] = y; pos[v * 3 + 2] = z; rad = Math.max(rad, x * x + y * y + z * z); }
  return { nv, pos, nrm, q, skin, c, rest, rad: Math.sqrt(rad) };
}

/* ---------- debris ---------- */
const KIND = [5, 5, 5, 5, 7, 7, 7, 6, 6, 4, 4, 1, 1, 0, 0, 2, 3]; // mostly basalt and gabbro, some breccia, obsidian and lava, now and then iron or gold
const CAP = MOBILE ? 320 : 640, KINDS = 4, PER = CAP / KINDS;
const mat = new THREE.ShaderMaterial({ uniforms: { tRock, uSun: { value: new V3(1, 0, 0) } },
  vertexShader: LOG_PARS_V + `attribute float aHeat, aKind; uniform vec3 uSun; varying vec3 vO, vNo, vVo, vLo; varying float vHeat, vKind;
void main(){ vO=position+aKind*3.7; vNo=normal; vHeat=aHeat; vKind=aKind; mat4 M=modelMatrix*instanceMatrix; mat3 M3=mat3(M); vVo=(cameraPosition-(M*vec4(position,1.0)).xyz)*M3; vLo=uSun*M3; gl_Position=projectionMatrix*viewMatrix*M*vec4(position,1.0); ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + ROCK_GLSL + `varying vec3 vO, vNo, vVo, vLo; varying float vHeat, vKind;
void main(){ ` + LOG_F + ` vec3 Vo=normalize(vVo), Lo=normalize(vLo); float layer=floor(vKind+0.5); Rk rk=rkMat(vO,normalize(vNo),Vo,Lo,layer,0.7,0.075);
  gl_FragColor=vec4(rockLit(rk,Vo,Lo,layer,clamp(0.3+vHeat,0.0,1.0),0.1)+vec3(1.6,0.4,0.05)*vHeat*(1.0-rk.h)*step(1.5,layer),1.0); }` });
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new V3(), _s = new V3();
export class Debris {
  constructor(group, tGround, sun) {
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
  spawn(pos, vel, size, heat = 0) { const i = this.next; this.next = (i + 1) % CAP; this.live = Math.min(CAP, this.live + 1);
    this.p.set([pos.x, pos.y, pos.z], i * 3); this.v.set([vel.x, vel.y, vel.z], i * 3); _p.randomDirection(); this.ax.set([_p.x, _p.y, _p.z], i * 3); this.ang[i] = Math.random() * 6; this.w[i] = 0.2 + Math.random() * 1.6; this.size[i] = size; this.heat[i] = heat; }
  update(dt, GM, coreR) {
    const { p, v, ax, ang, w, size, heat } = this;
    for (let i = 0; i < CAP; i++) { const o = i * 3, k = i % KINDS, j = (i / KINDS) | 0, m = this.meshes[k];
      if (size[i] > 0) { const x = p[o], y = p[o + 1], z = p[o + 2], r2 = x * x + y * y + z * z, r = Math.sqrt(r2);
        if (r < coreR) size[i] = 0; // swallowed by the core
        else { const g = -GM / (r2 * r) * dt; v[o] += x * g; v[o + 1] += y * g; v[o + 2] += z * g; p[o] += v[o] * dt; p[o + 1] += v[o + 1] * dt; p[o + 2] += v[o + 2] * dt; ang[i] += w[i] * dt; heat[i] = Math.max(0, heat[i] - dt * 0.12); } }
      _q.setFromAxisAngle(_p.set(ax[o], ax[o + 1], ax[o + 2]), ang[i]); _m.compose(_p.set(p[o] - eye.x, p[o + 1] - eye.y, p[o + 2] - eye.z), _q, _s.setScalar(size[i]));
      m.setMatrixAt(j, _m); m.geometry.attributes.aHeat.array[j] = heat[i]; }
    for (const m of this.meshes) { m.instanceMatrix.needsUpdate = true; m.geometry.attributes.aHeat.needsUpdate = true; }
  }
  dispose() { for (const m of this.meshes) { this.group.remove(m); m.geometry.dispose(); } this.meshes = []; }
}
