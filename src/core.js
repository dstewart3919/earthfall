/* The Earth's core, left behind when the planet breaks up.
   It starts as a ball of liquid metal that sloshes as the pressure comes off, then cools: plates of crust
   grow outwards from cold spots, the gaps between them narrow to glowing cracks, the cracks go out, and
   what is left is a hard, slightly lumpy iron spheroid lit by the sun.

   The look is taken from two effects in fx-lab (src/engine/effects/orbfx_list.js):
   'Magma (cracked plates)' for the plates, the cracks that open into lava, each slab tilted its own way and
   the blackbody colour ramp; and 'Magma (lit crust, glowing cracks)' for the temperature field that decides
   where the crust has set. Everything is driven by two floats: uCool (0 liquid, 1 solid) and uPh, a clock
   that runs while the metal is liquid and stops as it sets, so the surface freezes where it is. */
import * as THREE from 'three';
import { R, eye, sunDir, LOG_PARS_V, LOG_V, LOG_PARS_F, LOG_F } from './world.js';

export const CORE_R = R * 0.5;
const COOL_START = 3, COOL_TIME = 55; // seconds after the break-up

const WOBBLE = `uniform float uPh, uAmp, uLump;
float slosh(vec3 d){ return sin(dot(d,vec3(1.7,2.3,-1.1))+uPh*1.3)*0.45+sin(dot(d,vec3(-2.9,1.3,2.6))-uPh*1.9+1.7)*0.3+sin(dot(d,vec3(3.1,-4.2,3.7))+uPh*2.7)*0.25; }
float lump(vec3 d){ return sin(dot(d,vec3(2.1,-1.4,1.9))+0.6)*0.5+sin(dot(d,vec3(-3.3,2.8,1.2))+2.1)*0.3+sin(dot(d,vec3(1.3,4.6,-3.9)))*0.2; }
vec3 shape(vec3 d){ return d*(1.0+uAmp*slosh(d)+uLump*lump(d)); }`;

const mat = new THREE.ShaderMaterial({
  uniforms: { uSun: { value: sunDir }, uCool: { value: 0 }, uPh: { value: 0 }, uAmp: { value: 0 }, uLump: { value: 0.018 } },
  vertexShader: LOG_PARS_V + WOBBLE + `varying vec3 vP, vN, vW;
void main(){ vec3 d=normalize(position), p=shape(d);
  vec3 t1=normalize(cross(d,abs(d.z)<0.9?vec3(0.0,0.0,1.0):vec3(1.0,0.0,0.0))), t2=cross(d,t1);
  vec3 n=normalize(cross(shape(normalize(d+t1*0.03))-p,shape(normalize(d+t2*0.03))-p));
  vP=d; vN=mat3(modelMatrix)*n; vec4 w=modelMatrix*vec4(p,1.0); vW=w.xyz-cameraPosition; gl_Position=projectionMatrix*viewMatrix*w; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + `uniform vec3 uSun; uniform float uCool, uPh; varying vec3 vP, vN, vW;
float h31(vec3 p){ return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453); }
float vn(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ return vn(p)*0.5+vn(p*2.03+7.1)*0.3+vn(p*4.1+3.7)*0.2; }
// distance to the edge of the cell, and the cell's id (fx-lab's mpVor)
vec2 vor(vec3 x,out vec3 rc){ vec3 i=floor(x), f=fract(x), r1=vec3(0.0), r2=vec3(1.0); float d1=8.0, d2=8.0, id=0.0;
  for(int z=-1;z<=1;z++) for(int y=-1;y<=1;y++) for(int k=-1;k<=1;k++){ vec3 g=vec3(float(k),float(y),float(z)), r=g+vec3(h31(i+g),h31(i+g+17.3),h31(i+g+41.9))-f; float d=dot(r,r);
    if(d<d1){ d2=d1; r2=r1; d1=d; r1=r; id=h31(i+g+5.1); } else if(d<d2){ d2=d; r2=r; } }
  rc=r1; return vec2(dot(0.5*(r1+r2),normalize(r2-r1+1e-5)),id); }
// fx-lab's blackbody ramp
vec3 bb(float t){ float x=clamp(t,0.0,1.38); vec3 c=mix(vec3(0.0),vec3(0.25,0.006,0.0),smoothstep(0.05,0.22,x)); c=mix(c,vec3(1.3,0.11,0.0),smoothstep(0.2,0.46,x));
  c=mix(c,vec3(3.0,1.28,0.0),smoothstep(0.44,0.72,x)); c=mix(c,vec3(7.0,3.8,0.18),smoothstep(0.66,0.96,x)); return mix(c,vec3(16.0,11.0,2.6),smoothstep(0.96,1.32,x)); }
void main(){ ` + LOG_F + `
  vec3 p=normalize(vP), n=normalize(vN), V=normalize(-vW); float c=uCool;
  vec3 ad=p+vec3(sin(uPh*0.9+p.y*2.1),sin(uPh*0.7+p.z*1.7),sin(uPh*1.1+p.x*1.9))*0.09, q=ad*3.4; // the liquid carries the plates
  vec3 jag=(vec3(fbm(q*1.3),fbm(q*1.3+4.1),fbm(q*1.3+8.7))-0.5)*0.4, rc, rs;
  vec2 v1=vor(q+jag,rc), v2=vor(q*2.7+jag*1.2+vec3(2.3,6.7,4.1),rs);
  float T=fbm(ad*1.6+vec3(0.0,uPh*0.25,0.0)), hue=fbm(ad*3.0+vec3(0.0,-uPh*0.5,uPh*0.2));
  float set=smoothstep(0.0,1.0,c*1.4-(T-0.5)*0.7); // how far this spot has set: cold spots first
  float gap=mix(0.62,0.007,pow(set,0.55)); // plates grow from the middle of each cell until only cracks are left
  float wall=smoothstep(gap*0.8,gap*1.05+0.006,v1.x), shoulder=pow(smoothstep(gap,gap+0.06,v1.x),0.45);
  float sub=(1.0-smoothstep(0.0,0.012,v2.x))*wall*(1.0-smoothstep(0.55,0.95,c)); // fine cracks in new crust, healing as it hardens
  float crust=clamp(wall*(1.0-sub*0.6),0.0,1.0), molten=1.0-crust;
  float skin=smoothstep(0.5,0.15,hue)*molten*smoothstep(0.05,0.5,c); // a dull skin on liquid that is cooling
  float tm=mix(1.0,0.42,smoothstep(0.0,0.7,c))*(0.72+0.56*hue)*(1.0-skin*0.5)*(1.0-smoothstep(0.82,1.0,c)*0.62);
  vec3 em=bb(tm)*molten*0.13;
  em+=vec3(1.2,0.2,0.01)*(1.0-smoothstep(gap,gap+0.12,v1.x))*crust*(1.0-c)*0.5; // light from the cracks on their walls
  em+=bb(0.34*(1.0-set))*crust*0.2; // new crust is still red hot
  // crust: blue-black slag at first, bare iron once it is hard
  float metal=smoothstep(0.6,1.0,c), grain=0.75+0.5*fbm(p*46.0);
  vec3 alb=mix(vec3(0.03,0.034,0.046)*(0.7+0.6*v1.y),mix(vec3(0.105,0.108,0.118),vec3(0.13,0.105,0.09),smoothstep(0.4,0.75,fbm(p*5.0+11.0)))*(0.65+0.7*v1.y)*grain,metal);
  vec3 tilt=normalize(vec3(h31(vec3(v1.y*91.7,1.0,2.0)),h31(vec3(v1.y*13.1,3.0,5.0)),h31(vec3(v1.y*47.3,7.0,1.0)))-0.5);
  vec3 nn=normalize(n+(tilt-n*dot(tilt,n))*0.3*shoulder*crust); // each slab tilted its own way
  float l=max(dot(nn,uSun),0.0), spec=pow(max(dot(nn,normalize(uSun+V)),0.0),mix(18.0,48.0,metal))*mix(0.1,0.65,metal)*grain*step(0.0,dot(n,uSun));
  float rim=pow(1.0-max(dot(nn,V),0.0),4.0);
  vec3 lit=alb*(l*2.0+0.07)+vec3(1.0,0.95,0.88)*spec+vec3(0.03,0.036,0.05)*rim*metal;
  gl_FragColor=vec4(lit*crust+em,1.0); }`
});
// the hot gas round it while it is liquid
const haloMat = new THREE.ShaderMaterial({ uniforms: { uK: { value: 0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.BackSide,
  vertexShader: LOG_PARS_V + `varying vec3 vN, vV; void main(){ vN=normalMatrix*normal; vec4 mv=modelViewMatrix*vec4(position,1.0); vV=-mv.xyz; gl_Position=projectionMatrix*mv; ` + LOG_V + `}`,
  fragmentShader: LOG_PARS_F + `uniform float uK; varying vec3 vN, vV; void main(){ ` + LOG_F + ` float f=abs(dot(normalize(vN),normalize(vV))); gl_FragColor=vec4(vec3(1.6,0.42,0.06)*pow(smoothstep(0.0,0.62,f),2.5)*uK,1.0); }` });

let mesh = null, halo = null, ph = 0;
export function start(group) {
  stop(group); ph = Math.random() * 20;
  mesh = new THREE.Mesh(new THREE.SphereGeometry(1, 128, 80), mat); mesh.frustumCulled = false; mesh.scale.set(CORE_R, CORE_R, CORE_R * 0.97);
  halo = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), haloMat); halo.frustumCulled = false; halo.renderOrder = 4;
  group.add(mesh, halo); update(0, 0);
}
export function stop(group) { if (mesh) { group.remove(mesh, halo); mesh.geometry.dispose(); halo.geometry.dispose(); mesh = halo = null; } }
/** 0 liquid, 1 solid iron */
export const coolAt = t => { const c = Math.min(1, Math.max(0, (t - COOL_START) / COOL_TIME)); return c * c * (3 - 2 * c); };
export function update(t, dt) {
  if (!mesh) return;
  const c = coolAt(t), fluid = (1 - c) * (1 - c), U = mat.uniforms;
  ph += dt * (0.25 + 1.5 * fluid) * (c < 1 ? 1 : 0) * fluid; // the clock stops as it sets
  U.uPh.value = ph; U.uCool.value = c; U.uAmp.value = 0.1 * Math.exp(-t / 9) + 0.022 * fluid;
  const s = CORE_R * (1 + 0.07 * Math.exp(-t * 0.45) * Math.cos(t * 2.4)); // it rings as the pressure comes off
  mesh.scale.set(s, s, s * 0.97); mesh.rotation.z += dt * 0.04; mesh.position.copy(eye).negate();
  halo.scale.setScalar(s * 1.3); halo.position.copy(mesh.position); haloMat.uniforms.uK.value = 0.2 * fluid; halo.visible = fluid > 0.01;
}
