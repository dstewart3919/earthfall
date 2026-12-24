/* Every world as you see it from very far away: a small ball with its own colours, lit by the sun. It stands in for a world that has not been made
   yet, and for one too far off for the scene to reach. It is drawn at an easy distance, at the size and in the direction the real one has. */
import * as THREE from 'three';
import { V3, eye, sunDir, LOG_PARS_V, LOG_V, LOG_PARS_F, LOG_F } from './world.js';
import { WORLDS } from './worlds.js';
export const group = new THREE.Group(), FAR = 4e8; const geo = new THREE.SphereGeometry(1, 40, 24), map = { value: null }, list = [];
export async function init() { map.value = await new THREE.TextureLoader().loadAsync('assets/orbs.webp'); map.value.generateMipmaps = false; map.value.minFilter = THREE.LinearFilter; }
WORLDS.forEach((w, i) => { const mat = new THREE.ShaderMaterial({ uniforms: { t: map, uSun: { value: sunDir }, uAt: { value: new THREE.Vector2(i % 3, 2 - Math.floor(i / 3)) }, uAir: { value: new V3(...(w.air ? w.air.Mc : [0, 0, 0])).multiplyScalar(w.air ? 0.35 : 0) } },
  vertexShader: LOG_PARS_V + `varying vec3 vN, vV; void main(){ vN=position; vec4 p=modelMatrix*vec4(position,1.0); vV=-p.xyz; gl_Position=projectionMatrix*viewMatrix*p; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + `uniform sampler2D t; uniform vec3 uSun, uAir; uniform vec2 uAt; varying vec3 vN, vV; void main(){ ` + LOG_F + ` vec3 n=normalize(vN); vec2 q=vec2(atan(n.y,n.x)/6.2831853+0.5,asin(clamp(n.z,-1.0,1.0))/3.14159265+0.5); vec3 c=pow(textureLod(t,(uAt+clamp(q,vec2(0.004,0.008),vec2(0.996,0.992)))/3.0,0.0).rgb,vec3(2.2)); float l=max(dot(n,uSun),0.0), rim=pow(1.0-max(dot(n,normalize(vV)),0.0),3.0); gl_FragColor=vec4(c*(l*2.1+0.004)+uAir*rim*l*1.6,1.0); }` });
  const m = new THREE.Mesh(geo, mat); m.frustumCulled = false; m.visible = false; group.add(m); const o = { w, m, ring: null };
  if (w.rings) { const r = new THREE.Mesh(new THREE.RingGeometry(w.rings.r0, w.rings.r1, 64, 1), new THREE.ShaderMaterial({ side: THREE.DoubleSide, transparent: true, depthWrite: false, vertexShader: LOG_PARS_V + `varying float r; void main(){ r=length(position.xy); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); ` + LOG_V + `}`, fragmentShader: LOG_PARS_F + `varying float r; void main(){ ` + LOG_F + ` float gap=smoothstep(0.03,0.015,abs(r-1.99)); gl_FragColor=vec4(vec3(0.62,0.54,0.42),(r<1.53 ? 0.35 : 0.85)*(1.0-gap)); }` })); r.frustumCulled = false; m.add(r); }
  list.push(o); });
const d = new V3(); /* the comet is far too small to be a ball in the sky: its glow stands for it (comet.js) */
/** swell: how much larger than life a world is drawn from here (nav.js) */
export function update(swell) { for (const { w, m } of list) { d.subVectors(w.C, eye); const l = d.length(), show = !w.small && w.state.phase !== 'gone' && (!w.awake || l > FAR); m.visible = show; if (w.awake) { const real = l <= FAR; w.ground.group.visible = real && w.state.phase !== 'gone'; w.end.group.visible = real; if (w.ground.extra) w.ground.extra.visible = real; } if (!show) continue; const D = l < 2e6 ? l : 2e6 * (1 + 0.05 * Math.log(l / 2e6)); m.position.copy(d).multiplyScalar(D / l); m.scale.setScalar(w.R * swell(w, l) * D / l); } }
