// Weapons and the end of the world. Everything here acts on the one Earth (earth.js + deform.js): an impact
// adds a crater to the deformation record, the terrain rebuilds around it, and it is there from orbit and from
// the ground alike. When integrity runs out, cracks open, then the planet bursts into rock-smasher shards.
import * as THREE from 'three';
import { R, MOBILE, V3, eye, sunDir, state, clamp, rand, LOG_PARS_V, LOG_V, LOG_PARS_F, LOG_F } from './world.js';
import * as Earth from './earth.js';
import { Deform } from './deform.js';
import { Fire } from './fire.js';
import * as Core from './core.js';
import { jagged, Debris } from './shards.js';
import { ROCK_GLSL, tRock } from './pom.js';
import { STRIDE, fracture, pickSites, generateRock } from './vendor/rock-smasher/js/rock.js';

export const group = new THREE.Group(); // lives in the world scene; positions are camera-relative
export const orbit = { yaw: 0, pitch: 0.3, dist: R * 3.4, q: new THREE.Quaternion() };
export const fx = { flash: 0 };
const _a = new V3(), _b = new V3(), _m = new THREE.Matrix4();
const items = []; // things in flight: { update(dt) -> false when done }
const rel = (obj, p) => obj.position.subVectors(p, eye);

const glow = (r, g, b) => new THREE.ShaderMaterial({ uniforms: { uK: { value: 1 }, uCol: { value: new V3(r, g, b) } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  vertexShader: LOG_PARS_V + `varying vec2 vUv; varying vec3 vN, vV; void main(){ vUv=uv; vN=normalMatrix*normal; vec4 mv=modelViewMatrix*vec4(position,1.0); vV=-mv.xyz; gl_Position=projectionMatrix*mv; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + `uniform float uK; uniform vec3 uCol; varying vec2 vUv; varying vec3 vN, vV; void main(){ ` + LOG_F + ` float f=pow(abs(dot(normalize(vN),normalize(vV))),1.5); gl_FragColor=vec4(uCol*uK*f,1.0); }` });
// meteors and asteroids: rock-smasher's boulder generator for the shape, parallax-tool rock for the surface
const rockMat = new THREE.ShaderMaterial({ uniforms: { tRock, uSun: Earth.U.uSun, uHot: { value: 0 }, uKind: { value: 5 }, uVel: { value: new V3(0, 0, 1) } },
  vertexShader: LOG_PARS_V + `uniform vec3 uSun; varying vec3 vO, vNo, vN, vVo, vLo; void main(){ vO=position; vNo=normal; mat3 M3=mat3(modelMatrix); vN=M3*normal; vVo=(cameraPosition-(modelMatrix*vec4(position,1.0)).xyz)*M3; vLo=uSun*M3; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + ROCK_GLSL + `uniform vec3 uVel; uniform float uHot, uKind; varying vec3 vO, vNo, vN, vVo, vLo;
void main(){ ` + LOG_F + ` vec3 Vo=normalize(vVo), Lo=normalize(vLo); Rk rk=rkMat(vO,normalize(vNo),Vo,Lo,uKind,0.75,0.075); // rock-smasher material with parallax (pom.js)
  float lead=max(dot(normalize(vN),normalize(uVel)),0.0);                       // the face ploughing through the air glows
  vec3 col=rockLit(rk,Vo,Lo,uKind,clamp(0.35+uHot,0.0,1.0),0.12)+mix(vec3(2.5,0.5,0.06),vec3(4.0,2.4,1.0),lead)*pow(lead,1.5)*uHot*(0.5+0.9*(1.0-rk.h));
  gl_FragColor=vec4(col,1.0); }` });
const rockGeos = [];
function rockGeo() {
  if (!rockGeos.length) for (let i = 0; i < 4; i++) { const g = generateRock({ form: 'boulder', curve: 1, seed: 11 + i * 37, size: 2, detail: MOBILE ? 14 : 20, facets: 8 + i * 2, cut: 0.55, sharp: 0.7, lumps: 0.4, rough: 0.45, elong: 0.15 + 0.12 * i, flat: 0.15 });
    const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.BufferAttribute(g.position, 3)); b.setAttribute('normal', new THREE.BufferAttribute(g.normal, 3)); b.setIndex(new THREE.BufferAttribute(g.index, 1)); rockGeos.push(b); }
  return rockGeos[(Math.random() * rockGeos.length) | 0];
}
const light = new THREE.DirectionalLight(0xfff0dd, 3); group.add(light, light.target, new THREE.AmbientLight(0x334466, 0.6));

export function cameraUpdate(camera) {
  orbit.pitch = clamp(orbit.pitch, -1.45, 1.45); orbit.dist = clamp(orbit.dist, R * 1.25, R * 12);
  const cp = Math.cos(orbit.pitch); _a.set(Math.cos(orbit.yaw) * cp, Math.sin(orbit.yaw) * cp, Math.sin(orbit.pitch)).multiplyScalar(orbit.dist);
  eye.copy(_a); camera.quaternion.setFromRotationMatrix(_m.lookAt(_a, _b.set(0, 0, 0), _b.set(0, 0, 1)));
}
export function startOrbitFrom(p) { const d = p.clone().normalize(); orbit.yaw = Math.atan2(d.y, d.x) + 0.5; orbit.pitch = clamp(Math.asin(d.z) * 0.6 + 0.15, -1, 1); orbit.dist = R * 3.4; }
/** point on the Earth under a screen ray (unit direction), or null */
export function pick(origin, dir) { const b = origin.dot(dir), c = origin.lengthSq() - R * R, h = b * b - c; if (h < 0 || state.phase === 'gone') return null; const t = -b - Math.sqrt(h); return t > 0 ? origin.clone().addScaledVector(dir, t).normalize() : null; }

const HEALTH = 5; // how much punishment the planet takes (1 = the old amount)
function hurt(amount) { if (state.phase !== 'alive') return; state.integ = Math.max(0, state.integ - amount / HEALTH); if (state.integ <= 0) { state.phase = 'cracking'; crackT = 0; planFracture(); } }
function shock(dir, size, col = [1, 0.6, 0.25]) {
  const m = new THREE.Mesh(new THREE.RingGeometry(0.965, 1, 96), glow(col[0] * 3, col[1] * 3, col[2] * 3)); m.quaternion.setFromUnitVectors(new V3(0, 0, 1), dir); group.add(m);
  const p = dir.clone().multiplyScalar(R * 1.012); let t = 0;
  items.push({ update(dt) { t += dt / 2.2; m.scale.setScalar(size * (0.1 + t)); rel(m, p); m.material.uniforms.uK.value = (1 - t) * (1 - t); if (t >= 1) { group.remove(m); return false; } } });
}
function fireball(dir, size) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), glow(6, 2.4, 0.6)); group.add(m); const p = dir.clone().multiplyScalar(R * 1.005); let t = 0;
  items.push({ update(dt) { t += dt / 2.6; m.scale.setScalar(size * (0.3 + 1.2 * Math.sqrt(t))); rel(m, p); m.material.uniforms.uK.value = Math.pow(1 - t, 2) * 1.6; if (t >= 1) { group.remove(m); return false; } } });
}
/** something hit the ground: dig the crater, scorch the surroundings, flash, shake */
export function impactAt(dir, radiusKm, damage, depthKm = radiusKm * 0.2) {
  hitDir.copy(dir); const c = Deform.add(dir, radiusKm, depthKm, state.t); if (c.through && !c.tube) { c.tube = true; Earth.addTunnel(c); fx.flash = 0.4; } Earth.invalidate(dir, (radiusKm * 2.7) / R);
  Fire.ignite(dir, Math.max(0.03, (radiusKm * 2.2) / R), 1, state.t); // the surroundings catch fire
  if (radiusKm > 30) { Earth.scarAt(dir, radiusKm, 1, 1); Earth.scarAt(dir, radiusKm * 2.2, 0.35, 0.5); } // the orbit-scale mark
  fireball(dir, radiusKm * 1.3); shock(dir, radiusKm * 6);
  if (radiusKm > 30 && state.phase === 'alive') { const D = rubble(), n = Math.min(MOBILE ? 14 : 26, 6 + radiusKm / 25); // blocks of crust thrown out of the hole
    for (let k = 0; k < n; k++) { const d = _b.randomDirection().addScaledVector(dir, 1.1).normalize(); D.spawn(_a.copy(dir).multiplyScalar(R + 20).addScaledVector(d, radiusKm * 0.5), _e.copy(d).multiplyScalar(rand(90, 330)), radiusKm * rand(0.07, 0.24), 1); } }
  const near = clamp(1 - (eye.distanceTo(_a.copy(dir).multiplyScalar(R)) - radiusKm) / (radiusKm * 40 + 200), 0, 1); // how much the camera feels it
  fx.flash = Math.max(fx.flash, 0.3 * near); state.shake = Math.max(state.shake, 0.7 * near); hurt(damage);
}

export const Weapons = {
  /** a small rock, for craters you can fly down and look at (about 8 km across) */
  meteor(dir, from) { this.asteroid(dir, from, rand(1.2, 2), 0.004); },
  asteroid(dir, fromPoint, sizeKm, damage = 0.07) {
    const m = new THREE.Mesh(rockGeo(), rockMat.clone()); m.material.uniforms.tRock = tRock; m.material.uniforms.uSun = Earth.U.uSun; m.material.uniforms.uKind.value = [5, 5, 7, 6, 4, 1, 2, 0][(Math.random() * 8) | 0]; m.frustumCulled = false;
    const size = sizeKm || rand(160, 260), vis = size < 10 ? 0.08 : size; m.scale.setScalar(vis); group.add(m); // a meteor is drawn bigger than life so it can be seen
    const trail = new THREE.Mesh(new THREE.ConeGeometry(1, 6, 12, 1, true), glow(5, 1.6, 0.4)); group.add(trail);
    const side = new V3().randomDirection().cross(dir).normalize(), from = fromPoint ? fromPoint.clone() : dir.clone().multiplyScalar(R * 2.6).addScaledVector(side, R * 1.4), to = dir.clone().multiplyScalar(R + Earth.groundAt(dir)); let t = 0; const spin = new V3().randomDirection();
    items.push({ update(dt) { t += dt / 2.4; const p = _a.copy(from).lerp(to, t * t); rel(m, p); m.rotateOnAxis(spin, dt * 2); const v = _b.copy(to).sub(from).normalize();
      const hot = clamp((1.25 - p.length() / R) * 5, sizeKm ? 0.8 : 0, 1); m.material.uniforms.uHot.value = hot; m.material.uniforms.uVel.value.copy(v); trail.visible = hot > 0.02; const ts = Math.max(vis, p.distanceTo(eye) * 0.004); trail.scale.set(ts * 1.3, ts * (1 + hot * 2), ts * 1.3); trail.quaternion.setFromUnitVectors(new V3(0, 1, 0), v.clone().negate()); trail.position.subVectors(p, eye).addScaledVector(v, -ts * 3 * (1 + hot * 2)); trail.material.uniforms.uK.value = hot;
      if (t >= 1) { group.remove(m, trail); m.material.dispose(); impactAt(dir, size * (size > 30 ? 3.0 : 2.2), damage, size > 30 ? size * 0.85 : undefined); return false; } } });
  },
  /** hold to burn: call every frame with the point under the finger */
  laser(dir, dt, camera) {
    if (!this.beam) { this.beam = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 10, 1, true), glow(6, 1.2, 0.5)); this.beam.frustumCulled = false; group.add(this.beam); }
    const B = this.beam; B.visible = !!dir; if (!dir) return;
    const hit = dir.clone().multiplyScalar(R), from = eye.clone().addScaledVector(_a.set(0, -1, 0).applyQuaternion(camera.quaternion), orbit.dist * 0.25).addScaledVector(_b.set(0.25, 0, -1).applyQuaternion(camera.quaternion), orbit.dist * 0.05);
    const d = hit.clone().sub(from), len = d.length(); B.position.copy(from).addScaledVector(d, 0.5).sub(eye); B.quaternion.setFromUnitVectors(new V3(0, 1, 0), d.normalize()); B.scale.set(30 + 8 * Math.sin(state.t * 50), len, 30 + 8 * Math.sin(state.t * 50));
    hitDir.copy(dir); const c = Deform.bore(dir, 150, 1100 * dt, state.t); Earth.invalidate(dir, (150 * 2.7) / R); if (c.through && !c.tube) { c.tube = true; Earth.addTunnel(c); fx.flash = 0.4; }
    Fire.ignite(dir, 0.06, 3 * dt, state.t); Earth.scarAt(dir, 170, 0.5, 0.25); hurt(0.02 * dt); state.shake = Math.max(state.shake, 0.08);
    if (Math.random() < dt * 5) shock(dir, 500, [1, 0.4, 0.3]);
  },
  /** the planet cracker: a two-second charge, then everything goes */
  cracker(dir) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 1, 16, 1, true), glow(2, 6, 4)); m.frustumCulled = false; group.add(m);
    const from = dir.clone().multiplyScalar(R * 9), hit = dir.clone().multiplyScalar(R); let t = 0, fired = false;
    items.push({ update(dt) { t += dt; const w = t < 2 ? 12 + t * 20 : 420 * Math.max(0, 1 - (t - 2) / 1.6); rel(m, _a.copy(from).lerp(hit, 0.5)); m.quaternion.setFromUnitVectors(new V3(0, 1, 0), dir); m.scale.set(w, R * 8, w); m.material.uniforms.uK.value = t < 2 ? 0.4 + 0.3 * Math.sin(t * 30) : 2;
      if (t >= 2 && !fired) { fired = true; impactAt(dir, 1400, 1.25, 900); fx.flash = 0.5; }
      if (t > 3.6) { group.remove(m); return false; } } });
  }
};

/* ---------- the end ---------- */
// fireballs that swell and burn through (noise dissolved by one float, uAge), and thin shock shells
const NOISE = `float bh(vec3 p){ return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453); }
float bn(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(mix(bh(i),bh(i+vec3(1,0,0)),f.x),mix(bh(i+vec3(0,1,0)),bh(i+vec3(1,1,0)),f.x),f.y),mix(mix(bh(i+vec3(0,0,1)),bh(i+vec3(1,0,1)),f.x),mix(bh(i+vec3(0,1,1)),bh(i+vec3(1,1,1)),f.x),f.y),f.z); }
float bf(vec3 p){ return bn(p)*0.5+bn(p*2.1)*0.3+bn(p*4.3)*0.2; }`;
const fireMat = () => new THREE.ShaderMaterial({ uniforms: { uAge: { value: 0 }, uSeed: { value: Math.random() * 50 }, uK: { value: 1 }, uScale: { value: 2 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: LOG_PARS_V + `varying vec3 vN, vV, vO; void main(){ vO=position; vN=normalMatrix*normal; vec4 mv=modelViewMatrix*vec4(position,1.0); vV=-mv.xyz; gl_Position=projectionMatrix*mv; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + NOISE + `uniform float uAge, uSeed, uK, uScale; varying vec3 vN, vV, vO; void main(){ ` + LOG_F + `
    vec3 d=normalize(vO); float f=abs(dot(normalize(vN),normalize(vV)));
    float body=bf(d*uScale*2.0+vec3(uSeed,uSeed*0.7,uAge*1.4))*0.7+bf(d*uScale*6.0-vec3(uAge*2.0,uSeed,0.0))*0.3;
    float burn=smoothstep(uAge*1.1-0.25,uAge*1.1,body), hot=clamp(body*1.7-uAge*1.3+0.3,0.0,1.0);
    vec3 col=mix(vec3(0.9,0.12,0.02),vec3(1.0,0.55,0.12),smoothstep(0.1,0.5,hot)); col=mix(col,vec3(1.0,0.85,0.6),smoothstep(0.75,1.0,hot));
    gl_FragColor=vec4(col*burn*pow(f,0.7)*(1.0-smoothstep(0.75,1.0,uAge))*uK*(0.04+0.17*hot),1.0); }` });
const shockMat = () => new THREE.ShaderMaterial({ uniforms: { uK: { value: 1 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: LOG_PARS_V + `varying vec3 vN, vV; void main(){ vN=normalMatrix*normal; vec4 mv=modelViewMatrix*vec4(position,1.0); vV=-mv.xyz; gl_Position=projectionMatrix*mv; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + `uniform float uK; varying vec3 vN, vV; void main(){ ` + LOG_F + ` float rim=pow(1.0-abs(dot(normalize(vN),normalize(vV))),5.0); gl_FragColor=vec4(vec3(1.0,0.82,0.6)*rim*uK*1.6,1.0); }` });
const ball = new THREE.SphereGeometry(1, 48, 32);
let blast = [];
function startBlast() {
  endBlast();
  for (const [r0, r1, life, scale, k, delay] of [[0.5, 2.3, 3.2, 2.2, 0.55, 0], [0.7, 3.4, 5, 1.6, 0.35, 0.15], [0.9, 5.2, 7.5, 1.1, 0.2, 0.3], [0.3, 1.5, 12, 3, 0.3, 0.5]]) { const m = new THREE.Mesh(ball, fireMat()); m.material.uniforms.uScale.value = scale; m.rotation.set(Math.random() * 6, Math.random() * 6, 0); blast.push({ m, r0, r1, life, k, t: -delay }); }
  for (const [r1, life] of [[9, 2], [14, 3.4]]) blast.push({ m: new THREE.Mesh(ball, shockMat()), r0: 0.9, r1, life, k: 1, t: 0, shock: true });
  blast.forEach(b => { b.m.visible = false; b.m.frustumCulled = false; b.m.renderOrder = 5; group.add(b.m); });
}
function endBlast() { blast.forEach(b => { group.remove(b.m); b.m.material.dispose(); }); blast = []; }
function updateBlast(dt) {
  for (let i = blast.length - 1; i >= 0; i--) { const b = blast[i]; b.t += dt; const t = b.t / b.life;
    if (t >= 1) { group.remove(b.m); b.m.material.dispose(); blast.splice(i, 1); continue; } if (t < 0) continue;
    b.m.visible = true; b.m.scale.setScalar(R * (b.r0 + (b.r1 - b.r0) * (1 - Math.pow(1 - t, b.shock ? 2 : 3)))); b.m.position.copy(eye).negate();
    const u = b.m.material.uniforms, cam = eye.length(), near = clamp((cam - b.m.scale.x) / (cam * 0.3), 0, 1); // a shell fades out as it reaches the camera, so it never fills the screen
    if (b.shock) u.uK.value = (1 - t) * (1 - t) * near; else { u.uAge.value = t; u.uK.value = b.k * near; } }
}
// where the ship is, for the strike view: a green dot that stays the same size on screen
const marker = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), new THREE.MeshBasicMaterial({ color: 0x4dff88 })); marker.visible = false; group.add(marker);
export function showShip(pos, on) { marker.visible = on; if (!on) return; marker.position.subVectors(pos, eye); marker.scale.setScalar(marker.position.length() * 0.008 * (1 + 0.25 * Math.sin(state.t * 5))); }
let crackT = 0, chunks = null, core = null, goneT = 0, debris = null;
const FAR = R * 22, GM = 5.5e8, MAX_PIECES = MOBILE ? 130 : 240, _c = new V3(); // the core's pull, km3/s2: slow pieces fall back, fast ones escape
function rubble() { if (!debris) debris = new Debris(group, Earth.U.tGround, Earth.U.uSun); return debris; }
function shatter(P) { if (P.gen < 5 && P.part.nTri > 24 && chunks.length < MAX_PIECES) { P.kidSites = P.gen < 2 ? P.kidSites : null; P.splitAt = 0; } }
function burst(at, n, vel, count, heat) { // rubble thrown from a point of impact
  for (let k = 0; k < count; k++) { const d = new V3().randomDirection().addScaledVector(n, 0.3).normalize(); debris.spawn(_d.copy(at).addScaledVector(d, 40), _e.copy(vel).addScaledVector(d, rand(40, 220)), rand(40, 170), heat); } }
const _d = new V3(), _e = new V3();
const chunkMat = new THREE.ShaderMaterial({
  side: THREE.DoubleSide,
  uniforms: { ...Earth.U, tRock, uHot: { value: 1 }, uBurn: { value: 1 }, uWarm: { value: 1 } },
  vertexShader: LOG_PARS_V + `attribute float aSkin; attribute vec3 aQ; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN, vQ, vNo, vVo, vLo; varying float vSkin; void main(){ vUv=uv; vSkin=aSkin; mat3 M3=mat3(modelMatrix); vN=M3*normal; vNo=normal; vVo=(cameraPosition-(modelMatrix*vec4(position,1.0)).xyz)*M3; vLo=uSun*M3; vQ=aQ; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + ROCK_GLSL + `uniform sampler2D tDay; uniform vec3 uSun; uniform sampler2D tFire, tScar; uniform float uHot, uTime, uBurn, uWarm; varying vec2 vUv; varying vec3 vN, vQ, vNo, vVo, vLo; varying float vSkin;
float h1(vec3 p){ return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453); }
float vno(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z); }
void main(){ ` + LOG_F + ` vec3 n=normalize(vN); float l=max(dot(n,uSun),0.0);
  vec3 skin=pow(texture2D(tDay,vUv).rgb,vec3(2.2))*(l*1.7+0.05)*mix(1.0,0.35,uHot);
  if(vSkin>0.01){ // the surface is as it was at the end: charred, scarred and still burning (the same fire as on the ground, earth.js)
    vec3 up=normalize(vQ); vec2 fs=texture2D(tFire,vUv).rg; vec4 sc=texture2D(tScar,vUv); float en=vno(up*150.0+3.0);
    float fire=clamp((fs.r-0.1-0.06*en)*1.25*(0.6+0.9*en),0.0,1.0)*uBurn, chr=clamp((fs.g-0.08)*1.15,0.0,1.0);
    skin=mix(skin,skin*0.07,chr*0.92*(0.7+0.3*vno(up*420.0))); skin=mix(skin,skin*0.12,clamp(sc.g*1.2,0.0,1.0));
    vec3 fp=up*420.0, warp=vec3(vno(fp*0.5+uTime*0.35),vno(fp*0.5+5.0-uTime*0.3),vno(fp*0.5+9.0+uTime*0.25))-0.5;
    float roll=vno(fp+warp*2.2+vec3(0.0,0.0,uTime*0.9)), lick=vno(fp*2.6-warp*1.5+vec3(uTime*1.3,0.0,0.0));
    float I=fire*(0.25+1.5*roll*roll)*(0.55+0.9*lick)*mix(0.35,1.0,smoothstep(0.25,0.55,vno(fp*0.23+11.0)));
    vec3 fc=mix(vec3(0.9,0.09,0.01),vec3(1.0,0.42,0.05),smoothstep(0.12,0.5,I)); fc=mix(fc,vec3(1.0,0.82,0.3),smoothstep(0.6,1.1,I));
    skin=mix(skin,skin*0.25,fire*0.6)+fc*I*0.6+vec3(1.2,0.25,0.03)*chr*smoothstep(0.6,0.8,vno(up*90.0))*(0.1+0.5*uBurn); }
  // fracture faces: rock-smasher materials with parallax (pom.js), in layers by depth: broken crust, basalt, plates of
  // magma crust with molten cracks, and obsidian shot through with molten veins near the core. The cracks cool from white-orange to dull bronze.
  vec3 face=vec3(0.0);
  if(vSkin<0.99){ float depth=1.0-length(vQ), nz=vno(vQ*7.0); vec3 Vo=normalize(vVo), Lo=normalize(vLo);
    float layer=depth>0.34+0.1*nz ? 1.0 : depth>0.10+0.08*nz ? 0.0 : depth>0.035+0.03*nz ? 5.0 : 6.0;
    Rk rk=rkMat(vQ,normalize(vNo),Vo,Lo,layer,4.0,0.08);
    float heat=clamp(uHot*1.1+uWarm*smoothstep(0.08,0.4,depth),0.0,1.0);
    face=rockLit(rk,Vo,Lo,layer,heat,0.06)+vec3(1.5,0.32,0.04)*uHot*smoothstep(0.03,0.5,depth)*(0.2+0.6*(1.0-rk.h))*step(0.5,layer); }
  gl_FragColor=vec4(mix(face,skin,vSkin),1.0); }`
});
/* The planet breaks the way rock-smasher breaks a rock (its fracture code, unmodified): Voronoi sites crowd
   round the point of impact, so shards are small there and big far away; and the first big pieces go on
   breaking as they fly apart. */
let hitDir = new V3(1, 0, 0);
const N1 = 20, N2 = 100;
function pieceFromSoup(part, parent) {
  const J = part.jag || jagged(part), nv = J.nv, c = J.c, rest = J.rest, uv = new Float32Array(nv * 2); part.jag = null; // jagged cut faces from the rock generator (shards.js)
  const dC = _a.set(J.q[0], J.q[1], J.q[2]).normalize(), uC = Math.atan2(dC.y, dC.x) / (2 * Math.PI) + 0.5;
  for (let v = 0; v < nv; v++) { const d = _b.set(J.q[v * 3], J.q[v * 3 + 1], J.q[v * 3 + 2]).normalize(); let u = Math.atan2(d.y, d.x) / (2 * Math.PI) + 0.5; if (u - uC > 0.5) u -= 1; else if (uC - u > 0.5) u += 1; uv.set([u, Math.asin(clamp(d.z, -1, 1)) / Math.PI + 0.5], v * 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(J.pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(J.nrm, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('aSkin', new THREE.BufferAttribute(J.skin, 1)); g.setAttribute('aQ', new THREE.BufferAttribute(J.q, 3));
  const m = new THREE.Mesh(g, chunkMat); m.frustumCulled = false; group.add(m);
  const P = { m, part, c, rest, off: new V3(), v: new V3(), spin: new V3().randomDirection(), w: rand(0.05, 0.4), gen: parent ? parent.gen + 1 : 1, splitAt: 1e9, rad: J.rad, pos: J.pos, nv, shed: Math.random(), safe: 0 };
  if (parent) { P.safe = goneT + 0.8; // a child starts where it sat inside its parent, and is pushed off from the parent's middle
    m.quaternion.copy(parent.m.quaternion); const d = c.clone().sub(parent.c).multiplyScalar(R).applyQuaternion(parent.m.quaternion);
    P.off.copy(parent.off).add(d); P.v.copy(parent.v).addScaledVector(d.normalize(), rand(60, 260)); P.w = parent.w * rand(0.8, 2.2);
  } else { P.off.copy(c).multiplyScalar(R); const out = rest.clone().normalize(), facing = Math.max(0, out.dot(hitDir)); P.v.copy(out).multiplyScalar(rand(500, 1500) * (0.35 + rest.length()) * (1 + facing)).addScaledVector(new V3().randomDirection(), 220); }
  m.position.subVectors(P.off, eye); // in place from its first frame
  if (P.gen < 3 && part.nTri > (P.gen === 1 ? 30 : 160)) P.splitAt = goneT + (P.gen === 1 ? rand(0.5, 2.8) : rand(1.5, 5));
  return P;
}
/* The break-up is decided the moment the planet starts to fail, not when it bursts. The same Voronoi sites
   are handed to the terrain shader, which draws the glowing cracks exactly where the pieces will part:
   wide cracks between the first pieces, finer ones where those pieces will break again.
   The pattern is repeatable (the same fatal hit gives the same cracks) but never uniform: sites crowd round
   the hit, so cells are small there and large on the far side, and each piece breaks its own way. */
let plan = null;
function planFracture() {
  const base = new THREE.IcosahedronGeometry(1, MOBILE ? 4 : 6), bp = base.attributes.position.array, nTri = bp.length / 9, soup = new Float32Array(nTri * 3 * STRIDE);
  for (let v = 0; v < nTri * 3; v++) { const x = bp[v * 3], y = bp[v * 3 + 1], z = bp[v * 3 + 2]; soup.set([x, y, z, x, y, z, 0, 0, 0, x, y, z], v * STRIDE); } // last three: where the point sits in the whole planet
  const whole = { soup, nTri }, hit = hitDir.clone().multiplyScalar(0.92).toArray();
  const seed = 1 + (Math.round(hitDir.x * 40) * 73856093 ^ Math.round(hitDir.y * 40) * 19349663 ^ Math.round(hitDir.z * 40) * 83492791) % 99991; // from where the fatal hit landed
  const sites = pickSites(whole, [0, 0, 0], hit, Math.min(N1, MOBILE ? 14 : 20), seed, 0.55), kids = [];
  const parts = fracture(whole, sites).map((part, i) => {
    const c = [0, 0, 0], nv = part.nTri * 3; for (let v = 0; v < nv; v++) for (let k = 0; k < 3; k++) c[k] += part.soup[v * STRIDE + k] / nv;
    let own = 0, best = 1e9; sites.forEach((q, j) => { const d = Math.hypot(q[0] - c[0], q[1] - c[1], q[2] - c[2]); if (d < best) { best = d; own = j; } }); // a cell's middle is nearest its own site
    const kidSites = part.nTri > 30 ? pickSites(part, c, [c[0] * 0.5, c[1] * 0.5, c[2] * 0.5], MOBILE ? 4 : 5, seed + 17 * (i + 1), 0.5) : [];
    kidSites.forEach(q => { if (kids.length < N2) kids.push([q[0], q[1], q[2], own]); });
    part.jag = jagged(part); // done now, while the cracks are opening, so the burst itself does not stall
    return { part, kidSites };
  });
  plan = { parts };
  const U = Earth.U; U.uN1.value = sites.length; U.uN2.value = kids.length;
  sites.forEach((q, i) => U.uS1.value[i].set(q[0], q[1], q[2])); kids.forEach((q, i) => U.uS2.value[i].set(q[0], q[1], q[2], q[3]));
}
function buildChunks() { if (!plan) planFracture(); return plan.parts.map(p => { const P = pieceFromSoup(p.part, null); P.kidSites = p.kidSites; return P; }); }
function splitPiece(P) {
  const inner = P.c.clone().multiplyScalar(0.5).toArray(); // it cracks from the side that faced the blast
  const sites = P.kidSites && P.kidSites.length > 1 ? P.kidSites : pickSites(P.part, P.c.toArray(), inner, 4, 7 + P.part.nTri, 0.5);
  const parts = fracture(P.part, sites);
  if (parts.length < 2) return [P];
  group.remove(P.m); P.m.geometry.dispose();
  flashAt(P.off, R * 0.12 * Math.cbrt(P.part.nTri / 200));
  return parts.map(p => pieceFromSoup(p, P));
}
function flashAt(off, size) { // sparks where a piece breaks
  const m = new THREE.Mesh(ball, glow(2.2, 0.9, 0.28)); m.frustumCulled = false; group.add(m); const p = off.clone(); let t = 0; m.scale.setScalar(size * 0.4); rel(m, p); // in place from its first frame
  items.push({ update(dt) { t += dt / 0.7; m.scale.setScalar(size * (0.4 + t)); rel(m, p); m.material.uniforms.uK.value = (1 - t) * (1 - t); if (t >= 1) { group.remove(m); return false; } } });
}
export function update(dt, camera) {
  fx.flash = Math.max(0, fx.flash - dt * 1.4); state.shake = Math.max(0, state.shake - dt * 1.2);
  for (let i = items.length - 1; i >= 0; i--) if (items[i].update(dt) === false) items.splice(i, 1);
  light.position.copy(sunDir).multiplyScalar(10); Earth.coolScars(dt); Earth.setHeat(Deform.list, state.t); if (state.phase !== 'gone') Fire.update(dt, state.t); updateBlast(dt); if (debris && state.phase !== 'gone') debris.update(dt, 4e8, R * 0.995); // rubble thrown up by impacts falls back
  if (state.phase === 'cracking') {
    crackT += dt; state.crack = clamp(crackT / 5, 0, 1); Fire.engulf(state.crack, state.t); state.shake = Math.max(state.shake, state.crack * 0.8);
    if (crackT > 5.6) { Fire.engulf(1, state.t, true); Fire.upload(); state.phase = 'gone'; goneT = 0; fx.flash = 0.3; chunks = buildChunks(); rubble(); Core.start(group); core = true; startBlast(); }
  }
  if (state.phase === 'gone') {
    goneT += dt; state.atmoK = Math.max(0, 1 - goneT / 1.5); const hot = Math.max(0, 1 - goneT / 14); chunkMat.uniforms.uHot.value = hot; chunkMat.uniforms.uWarm.value = 0.12 + 0.88 * Math.exp(-goneT / 45); chunkMat.uniforms.uBurn.value = 0.14 + 0.86 * Math.exp(-goneT / 22);
    let split = 0; // at most one piece breaks per frame, to keep the frame rate
    for (let i = chunks.length - 1; i >= 0; i--) { const c = chunks[i];
      if (goneT > c.splitAt && !split) { split = 1; const kids = splitPiece(c); if (kids.length > 1) { chunks.splice(i, 1, ...kids); continue; } c.splitAt = 1e9; }
      if (c.splitAt > 0 && c.splitAt < 1e8 && chunks.length >= MAX_PIECES * 0.6) c.splitAt = 1e9; // the pieces that break by themselves leave room for those that break by hitting something
      if (c.off.lengthSq() > FAR * FAR) { group.remove(c.m); c.m.geometry.dispose(); chunks.splice(i, 1); } } // long gone
    const sdt = dt * Math.min(1, 0.15 + goneT * 0.5);
    for (const c of chunks) { // the core's pull, then the core itself
      const r = c.off.length(), n = _a.copy(c.off).divideScalar(r || 1), reach = Core.CORE_R + c.rad * 0.25;
      c.v.addScaledVector(n, -GM / Math.max(r * r, Core.CORE_R * Core.CORE_R) * sdt);
      const vn = c.v.dot(n);
      if (goneT > 2 && r < reach && vn < 0) {
        if (vn < -60) { c.v.addScaledVector(n, -1.3 * vn); burst(_b.copy(n).multiplyScalar(Core.CORE_R), n, c.v, Math.min(10, 3 + -vn / 50), 1); shatter(c); }
        else { c.v.addScaledVector(n, -vn).multiplyScalar(1 - Math.min(1, dt * 0.8)); c.off.copy(n).multiplyScalar(reach); c.w *= 1 - Math.min(1, dt * 1.5); } // too slow to bounce: it settles on the core
      }
      c.off.addScaledVector(c.v, sdt); c.m.position.subVectors(c.off, eye); c.m.rotateOnAxis(c.spin, c.w * dt);
      // it goes on shedding small rocks from its surface, fast at first and then a trickle
      c.shed += dt * (c.rad / R) * 2.6 * (0.15 + Math.exp(-goneT / 12));
      while (c.shed >= 1) { c.shed -= 1; const k = ((Math.random() * c.nv) | 0) * 3; _a.set(c.pos[k], c.pos[k + 1], c.pos[k + 2]).applyQuaternion(c.m.quaternion);
        const out = _b.copy(_a).normalize(); _a.add(c.off); debris.spawn(_a, _c.copy(c.v).addScaledVector(out, rand(15, 90)), rand(45, 190) * (Math.random() < 0.1 ? 2.2 : 1), hot * 0.5); }
    }
    // pieces that run into each other bounce, throw off rubble, and break again
    if (goneT > 1.2) for (let i = 0; i < chunks.length; i++) { const A = chunks[i]; if (A.safe > goneT) continue;
      for (let j = i + 1; j < chunks.length; j++) { const B = chunks[j]; if (B.safe > goneT) continue;
        const rr = (A.rad + B.rad) * 0.5, d = _a.subVectors(A.off, B.off), l2 = d.lengthSq(); if (l2 > rr * rr) continue;
        const n = d.divideScalar(Math.sqrt(l2) || 1), vr = _b.subVectors(A.v, B.v).dot(n); if (vr > -25) continue; // only when closing
        const ma = A.rad ** 3, mb = B.rad ** 3, J = -1.35 * vr / (1 / ma + 1 / mb); A.v.addScaledVector(n, J / ma); B.v.addScaledVector(n, -J / mb);
        const at = _c.copy(B.off).addScaledVector(n, B.rad * 0.5); burst(at, n, _b.copy(A.v).add(B.v).multiplyScalar(0.5), Math.min(12, 3 + -vr / 40), hot * 0.6); flashAt(at.clone(), Math.min(A.rad, B.rad) * 0.22);
        A.safe = B.safe = goneT + 0.8; shatter(ma < mb ? A : B); if (vr < -150) shatter(ma < mb ? B : A); A.w = Math.min(1.2, A.w + rand(0, 0.3)); B.w = Math.min(1.2, B.w + rand(0, 0.3)); break; } }
    debris.update(sdt, GM, Core.CORE_R * 0.97);
    Core.update(goneT, dt);
  }
}
/** the planet was destroyed in destroy mode: leave its wreckage for the flight view */
export function blowUp() { if (state.phase === 'gone') return; state.integ = 0; state.phase = 'cracking'; crackT = 5.7; }
export const stats = () => ({ pieces: chunks ? chunks.length : 0, tris: chunks ? chunks.reduce((n, c) => n + c.nv / 3, 0) : 0, debris: debris ? debris.live : 0 });
export function rebuild() {
  if (chunks) { chunks.forEach(c => { group.remove(c.m); c.m.geometry.dispose(); }); chunks = null; } if (core) { Core.stop(group); core = null; } if (debris) { debris.dispose(); debris = null; }
  endBlast(); plan = null; Earth.U.uN1.value = 0; state.integ = 1; state.phase = 'alive'; state.crack = 0; state.atmoK = 1; Earth.restore();
}
