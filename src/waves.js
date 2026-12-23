/* Shockwaves. A hit sends one running over the ground: it leaves the crater fast, slows, and fades out at a distance set by the size of
   the hit (the planet cracker's goes all the way round). There is no ring drawn on top of the planet: the wave is one record per hit, and
   - the ground's shader (WAVE_GLSL) shades its slope, throws up dust or spray behind it in streaks, and heats it near the crater,
   - the ground's vertices rise as it passes (WAVE_V),
   - the last pass of the picture (WARP_GLSL, used by post.js) bends the view along the front, and in the air above it. */
import * as THREE from 'three';
import { R, V3, clamp } from './world.js';
const N = 6;
export const WAVE_V = `uniform vec4 uWv[${N}], uWvP[${N}]; uniform int uWvN;
float waveLift(vec3 up){ float h=0.0; for(int i=0;i<${N};i++){ if(i>=uWvN) break; float d=(acos(clamp(dot(up,uWv[i].xyz),-1.0,1.0))-uWv[i].w)/uWvP[i].x; h+=uWvP[i].w*exp(-d*d*1.4)-uWvP[i].w*0.35*exp(-(d+2.2)*(d+2.2)*0.6); } return h; }`;
export const WAVE_GLSL = `uniform vec4 uWv[${N}], uWvP[${N}]; uniform vec3 uWvC[${N}]; uniform int uWvN;   // direction + how far out it is; width, strength, heat, height
void wavesOver(inout vec3 col, vec3 up, float water, float shade){
  for(int i=0;i<${N};i++){ if(i>=uWvN) break; vec4 W=uWv[i], P=uWvP[i]; float c=clamp(dot(up,W.xyz),-1.0,1.0), ang=acos(c), d0=(ang-W.w)/P.x; if(d0>3.0 || d0<-16.0) continue;
    vec3 away=(up*c-W.xyz)/max(sqrt(1.0-c*c),1e-3), e1=normalize(cross(W.xyz,vec3(0.31,0.17,0.93))), e2=cross(W.xyz,e1); vec2 az=vec2(dot(away,e1),dot(away,e2));
    float n1=vno(up*21.0+float(i)*7.0), n2=vno(up*78.0+float(i)*3.0), n3=vno(up*240.0+float(i)*5.0), d=d0+(n1-0.5)*2.6+(n2-0.5)*1.5+(n3-0.5)*0.7;                       // the front is ragged: it runs ahead in tongues
    float front=exp(-d*d*2.6), wake=d<0.0 ? exp(d*0.30) : exp(-d*d*2.6);
    float st=vno(vec3(az*34.0+n1*1.5,ang*9.0-W.w*4.0))*0.5+vno(vec3(az*110.0+n2,ang*26.0-W.w*9.0))*0.5; st=smoothstep(0.42,0.80,st);     // streaks thrown straight out from the hit
    float sun=max(dot(up,uSun),0.0)*shade;
    col*=1.0+clamp(-dot(away,uSun)*d*exp(-d*d)*3.2,-0.7,1.3)*P.y;                                                            // the slope of the swell, lit from the sun's side
    vec3 dust=mix(vec3(0.21,0.165,0.125),vec3(0.36,0.45,0.50),water)*(sun*1.7+0.05);
    col=mix(col,dust,clamp(P.y*(front*0.42+wake*(0.06+0.62*st)),0.0,0.72));
    float hot=P.z*(front*(0.35+1.1*n2*n2)+wake*st*0.40); col+=uWvC[i]*hot; } }
`;
/** screen-space: where to look instead, for the pixel whose ray is rd. Needs uEye (the world's own units), uCamX, uCamY */
export const WARP_GLSL = `uniform vec4 uWv[${N}], uWvP[${N}]; uniform int uWvN; uniform vec3 uEye, uCamX, uCamY, uCamZ;
vec2 warp(vec2 uv, out float crest){ crest=0.0; vec2 off=vec2(0.0); vec3 rd=normalize(uCamZ+(uv.x*2.0-1.0)*uCamX+(uv.y*2.0-1.0)*uCamY); float cx=0.5/dot(uCamX,uCamX), cy=0.5/dot(uCamY,uCamY);
  float b=dot(uEye,rd), h=b*b-dot(uEye,uEye)+${(R * 1.012 * R * 1.012).toFixed(1)}; bool ground=h>0.0 && -b>0.0; float t=ground ? max(-b-sqrt(h),1.0) : 0.0; vec3 up=ground ? normalize(uEye+rd*t) : vec3(0.0);
  for(int i=0;i<${N};i++){ if(i>=uWvN) break; vec4 W=uWv[i], P=uWvP[i]; vec3 D; float d, k;
    if(ground){ float c=clamp(dot(up,W.xyz),-1.0,1.0), w=P.x*3.2; d=(acos(c)-W.w)/w; if(abs(d)>3.5) continue; D=(up*c-W.xyz)/max(sqrt(1.0-c*c),1e-3); k=w*${R}.0/t; }
    else { vec3 oc=W.xyz*${R}.0-uEye; float s=dot(oc,rd); if(s<=0.0) continue; vec3 q=rd*s-oc; float l=length(q), w=P.x*${R}.0*4.0; d=(l-2.0*${R}.0*sin(min(W.w,3.1)*0.5))/w; if(abs(d)>3.5) continue; D=q/max(l,1.0); k=w/s*0.30; }   // over the limb: the shell of thrown air
    float a=(d*exp(-d*d)*2.0+0.6*(d+1.6)*exp(-(d+1.6)*(d+1.6)*1.5))*min(P.y,1.2); off-=vec2(dot(D,uCamX)*cx,dot(D,uCamY)*cy)*a*k*0.30; crest+=exp(-d*d*3.0)*P.y; }
  return clamp(off,vec2(-0.09),vec2(0.09)); }`;

export function makeWaves() {
  const list = [], U = { uWv: { value: Array.from({ length: N }, () => new THREE.Vector4()) }, uWvP: { value: Array.from({ length: N }, () => new THREE.Vector4()) }, uWvC: { value: Array.from({ length: N }, () => new V3()) }, uWvN: { value: 0 } };
  const left = w => w.k * w.reach * Math.exp(-w.t / w.tau);
  return { U, list,
    /** dir: where. a0: angle it starts at. reach: how much further it runs (radians). k: strength. heat: how hot near the crater */
    hit(dir, a0, reach, k = 1, col = [1, 0.42, 0.1], heat = 1) { if (list.length >= N) { let m = 0; list.forEach((w, i) => { if (left(w) < left(list[m])) m = i; }); if (left(list[m]) > k * reach) return; list.splice(m, 1); }
      list.push({ d: new V3().copy(dir), a0, reach, k, col, heat, t: 0, tau: 1.3 + reach * 1.25, w: clamp(0.008 + reach * 0.0095, 0.006, 0.034) }); },
    clear() { list.length = 0; U.uWvN.value = 0; },
    update(dt) { for (let i = list.length - 1; i >= 0; i--) { list[i].t += dt; if (list[i].t > list[i].tau * 3.4) list.splice(i, 1); }
      list.forEach((w, i) => { const g = 1 - Math.exp(-w.t / w.tau), out = g / (1 - Math.exp(-3.4)), S = w.k * Math.min(1, w.t * 5) * Math.pow(Math.max(0, 1 - out), 0.75) ; U.uWv.value[i].set(w.d.x, w.d.y, w.d.z, w.a0 + w.reach * g); U.uWvP.value[i].set(w.w * (0.75 + 0.9 * out), S, w.heat * S * Math.exp(-g * 3.2) * 2.2, Math.min(75, w.reach * 60) * S); U.uWvC.value[i].set(...w.col); }); U.uWvN.value = list.length; } };
}
