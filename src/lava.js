/* Lava that flows. The model is the user's own volcano demo (github.com/dstewart3919/volcano-lavaflow-ocean, lava_sim.js and
   lava_draw.js): a height-field flow of molten rock on the graphics card. Each cell keeps how thick the lava is, how hot its core
   and its skin are, and how much has frozen. It moves only where thickness and slope beat its strength, with momentum, gets stiffer
   as it cools, and freezes into rock that later flows have to find a way round.

   Here it runs in square windows laid on the ground over the biggest fresh wounds. The bed is the world's own ground, damage and
   all (terrain.js), so lava runs down the real walls and pools on the real floor. It is fed by melt on the walls of a new crater and
   by open fissures. The ground's shader draws it (LAVA_GLSL), so there is no second surface and it is there from orbit and from the
   ground alike. Sizes: whatever a window covers, the model sees it as 640 m across, so big and small craters flow alike. */
import * as THREE from 'three';
import { R, MOBILE, V3, rand, clamp } from './world.js';

const NW = MOBILE ? 2 : 3, N = MOBILE ? 160 : 224, SPAN = 640, DX = SPAN / N, SRC = 4, STEP = 0.05, LIFE = 170;
const HEAD = `precision highp float; precision highp sampler2D; uniform sampler2D uB,uS,uV,uF; const float uDt=${STEP}, uDx=${DX.toFixed(5)}; const int N=${N};
vec4 T4(sampler2D t,ivec2 p){ return texelFetch(t,p,0); }`;
// how much runs to each neighbour: slope speeds it up, heat and thickness decide the drag (solved implicitly, so deep fast lava stays stable)
const FLUX = HEAD + `layout(location=0) out vec4 o0;
void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec4 s=T4(uS,p), was=T4(uF,p); float h=s.x; if(h<1e-4){ o0=vec4(0.0); return; }
  float z=T4(uB,p).x+s.z+h, T=s.y, mu=exp(-5.5*max(1.0-T,0.0)), ty=mix(0.75,0.006,smoothstep(0.6,0.9,T)), drag=9.8/(8.0*max(mu,1e-4)*h*h)+0.8, push=9.8*uDt*uDt/uDx, cap=min(14.0*uDt/uDx,0.3)*h; vec4 f;
  const ivec2 D[4]=ivec2[4](ivec2(1,0),ivec2(-1,0),ivec2(0,1),ivec2(0,-1));
  for(int i=0;i<4;i++){ ivec2 q=p+D[i]; f[i]=0.0; if(any(lessThan(q,ivec2(0)))||any(greaterThanEqual(q,ivec2(N)))) continue; vec4 a=T4(uS,q); float hs=h*(z-(T4(uB,q).x+a.z+a.x))/uDx; hs=hs>0.0?max(hs-ty,0.0):hs; f[i]=clamp((was[i]+push*hs)/(1.0+drag*uDt),0.0,cap); }
  float sum=f.x+f.y+f.z+f.w; if(sum>0.9*h) f*=0.9*h/sum; o0=f; }`;
// sum what came and went, feed it, cool it, freeze it
const UPD = HEAD + `layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; uniform sampler2D tScar; uniform vec3 uC,uT,uBt; uniform float uHalf,uSeep; uniform vec4 uSrc[${SRC}]; uniform vec2 uSeed;
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); } float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f); return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y); }
void main(){ ivec2 p=ivec2(gl_FragCoord.xy); vec4 s=T4(uS,p), v=T4(uV,p), f=T4(uF,p), bed=T4(uB,p); ivec2 X=ivec2(1,0), Z=ivec2(0,1), n=ivec2(N-1), a=max(p-X,ivec2(0)), b=min(p+X,n), c=max(p-Z,ivec2(0)), d=min(p+Z,n);
  vec4 in4=vec4(p.x>0?T4(uF,a).x:0.0,p.x<n.x?T4(uF,b).y:0.0,p.y>0?T4(uF,c).z:0.0,p.y<n.y?T4(uF,d).w:0.0), sa=T4(uS,a), sb=T4(uS,b), sc=T4(uS,c), sd=T4(uS,d);
  float keep=max(s.x-(f.x+f.y+f.z+f.w),0.0), inn=in4.x+in4.y+in4.z+in4.w, h=keep+inn, T=s.y, K=v.z, age=s.w;
  if(inn>1e-6){ T=(T*keep+dot(in4,vec4(sa.y,sb.y,sc.y,sd.y)))/max(keep+inn,1e-5); K=(K*keep+dot(in4,vec4(T4(uV,a).z,T4(uV,b).z,T4(uV,c).z,T4(uV,d).z)))/max(keep+inn,1e-5); age*=max(1.0-inn/max(h,0.02)*2.0,0.0); }
  vec2 vel=vec2(f.x-f.y+in4.x-in4.y,f.z-f.w+in4.z-in4.w)*0.5/uDt*uDx/max(h,0.2); vel=mix(v.xy,vel,0.12); if(h<0.02) vel*=0.9;
  // melt: runs out of the walls of fresh craters in streaks, and wells up from open fissures
  vec2 q=(vec2(p)+0.5)/float(N)*2.0-1.0; float feed=0.0;
  for(int i=0;i<${SRC};i++){ vec4 S=uSrc[i]; if(S.w<=0.0) continue; float r=length(q-S.xy)/S.z; if(r>1.0) continue; float an=vn(q/S.z*3.0+uSeed)*0.6+vn(q/S.z*9.0+uSeed*3.0)*0.4; feed+=S.w*smoothstep(1.0,0.8,r)*(smoothstep(0.50,0.64,an)+0.10*smoothstep(0.35,0.0,r)); }
  if(bed.y>0.5){ vec3 g=normalize(uC+(uT*q.x+uBt*q.y)*uHalf); float m=texture(tScar,vec2(atan(g.y,g.x)/6.2831853+0.5,asin(clamp(g.z,-1.0,1.0))/3.14159265+0.5)).b; feed+=uSeep*m*m; }
  feed*=bed.y*smoothstep(9.0,5.0,h); if(feed>0.001){ h+=feed*uDt; T=mix(T,1.0,min(feed*uDt*6.0/max(h,0.05),1.0)); K=mix(K,1.0,min(feed*uDt*4.0/max(h,0.05),1.0)); age*=0.97; }
  float sp=length(vel);
  if(h>0.005){ K-=uDt*(0.085*K*K*K*K+0.05*K)*0.34; K+=(T-K)*uDt*(0.014+0.065*min(sp,4.5)); T-=uDt*0.0019*(0.25+0.75*K)/max(h,0.22); } else { K-=uDt*0.04*K; T=min(T,K+0.25); T-=uDt*0.025*T; }
  float under=bed.z; K=mix(K,min(K,0.04),1.0-exp(-uDt*2.6*under)); T-=uDt*under*0.075/max(h,0.3); T=clamp(T,0.0,1.0); K=clamp(K,0.0,T+0.02);
  // a deep hot pool keeps its edge hot, so it runs over instead of damming itself in
  vec4 pool=smoothstep(vec4(0.7),vec4(2.4),vec4(sa.x,sb.x,sc.x,sd.x))*vec4(sa.y,sb.y,sc.y,sd.y); float warm=max(max(pool.x,pool.y),max(pool.z,pool.w))*(1.0-under); if(h>0.0&&warm>T) T+=(warm-T)*min(uDt*2.5,1.0);
  float so=max(s.z-smoothstep(0.8,0.95,warm)*0.12*uDt,0.0), ds=min(h,(smoothstep(0.72,0.56,T)*(0.35+1.6*under)+(h<0.05&&T<0.7?0.2:0.0))*uDt); h-=ds; so+=ds; if(h<0.004&&T<0.72){ so+=h; h=0.0; }
  if(any(lessThan(p,ivec2(2)))||any(greaterThan(p,n-2))) h=0.0;
  age=min(age+uDt*(h>0.05?0.004+0.02*(1.0-K):0.012),1.0); o0=vec4(h,T,min(so,14.0),age); o1=vec4(vel,K,0.0); }`;
// smoothed copies the ground's shader reads: all windows side by side in one picture
const DISP = HEAD + `layout(location=0) out vec4 o0; layout(location=1) out vec4 o1; uniform float uX;
vec2 H(ivec2 p){ p=clamp(p,ivec2(0),ivec2(N-1)); vec4 s=T4(uS,p); float o=s.x+s.z; return vec2(o,T4(uB,p).x+o); }
void main(){ ivec2 p=ivec2(gl_FragCoord.xy)-ivec2(int(uX),0); vec4 s=T4(uS,p), v=T4(uV,p); vec2 c=H(p), l=H(p+ivec2(-1,0)), r=H(p+ivec2(1,0)), d=H(p+ivec2(0,-1)), u=H(p+ivec2(0,1)), a=H(p+ivec2(-1,-1)), b=H(p+ivec2(1,-1)), e=H(p+ivec2(-1,1)), g=H(p+ivec2(1,1));
  float off=c.x*0.25+(l.x+r.x+d.x+u.x)*0.125+(a.x+b.x+e.x+g.x)*0.0625; vec2 gr=vec2((r.y-l.y)*2.0+b.y+g.y-a.y-e.y,(u.y-d.y)*2.0+e.y+g.y-a.y-b.y)/(8.0*uDx); o0=vec4(off,v.z,s.x>0.01?s.y:s.y*0.9,s.w); o1=vec4(gr,v.xy); }`;

/** for the ground's shader: lava over whatever is there. Needs tRock, emit(), gEm */
export const LAVA_GLSL = `
uniform sampler2D tLv0, tLv1; uniform vec4 uLvC[${NW}], uLvT[${NW}]; uniform int uLvN;
vec3 lavaCol(float t){ float k=clamp(t,0.0,1.1), k2=k*k; return vec3(1.0,0.02+0.45*k2*k,0.004+0.16*k2*k2*k2)*(k2*k2*k*7.5)*smoothstep(0.2,0.42,k); } // glow by temperature: dull red, orange, yellow
vec4 skin(vec2 u, vec2 gx, vec2 gy){ return textureGrad(tRock,vec3(u,0.0),gx,gy); }
void lavaOver(inout vec3 col, vec3 up, vec3 N, vec3 V, float dist, float time, float shade){
  for(int i=${NW - 1};i>=0;i--){ if(i>=uLvN) continue; vec4 C=uLvC[i], Tn=uLvT[i]; if(Tn.w<=0.0) continue; float cz=dot(up,C.xyz); if(cz<0.1) continue; vec3 Bt=cross(C.xyz,Tn.xyz); vec2 q=vec2(dot(up,Tn.xyz),dot(up,Bt))/(cz*C.w); if(max(abs(q.x),abs(q.y))>0.97) continue;
    vec2 uv=q*0.5+0.5, dx=dFdx(uv), dy=dFdy(uv), at=vec2((uv.x+float(i))/${NW}.0,uv.y); vec4 a=textureLod(tLv0,at,0.0); if(a.x<0.02) continue; vec4 b=textureLod(tLv1,at,0.0);
    // the crust: rock-smasher's magma plates, carried along by the flow, in two sizes that follow the distance
    float wide=2.0*C.w*${R}.0, lv=clamp(log2(wide/max(dist*0.45,0.02)),4.0,12.0), k=smoothstep(0.42,0.58,fract(lv)), f0=exp2(floor(lv)); vec2 vel=b.zw/${SPAN}.0; float sp=length(b.zw), mv=smoothstep(0.02,0.25,sp); const float TP=1.1;
    float p0=fract(time/TP), p1=fract(time/TP+0.5), w=abs(p0*2.0-1.0)*mv; vec4 P=vec4(0.0);
    for(int j=0;j<2;j++){ float f=f0*(j==0?1.0:2.0), wj=j==0?1.0-k:k; if(wj<0.01) continue; vec2 m=vel*6.0*TP*min(1.0,0.5/max(length(vel)*6.0*TP*f,1e-4))*mv; vec2 u0=(uv-m*(p0-0.5))*f, u1=(uv-m*(p1-0.5))*f+vec2(0.37,0.61)*mv; vec4 s0=skin(u0,dx*f,dy*f); P+=wj*(w>0.02 ? mix(s0,skin(u1,dx*f,dy*f),w) : s0); }
    float hgt=P.a, br=hgt*0.5+0.25*P.r, cov=smoothstep(0.03+0.10*br,0.10+0.10*br,a.x)*Tn.w*smoothstep(0.97,0.90,max(abs(q.x),abs(q.y))); if(cov<0.01) continue;
    float skinT=a.y, core=a.z, open=clamp((core-0.45)*2.2,0.0,1.0)*(1.0-0.75*a.w), T=skinT+(P.r-0.35)*0.30*smoothstep(0.05,0.5,skinT)*(1.25-skinT), crack=smoothstep(0.62+0.10*open,0.30,hgt)*open; T=max(T,core*crack*0.97); T-=0.12*smoothstep(0.4,0.9,hgt)*(1.0-smoothstep(0.75,0.95,skinT));
    float rock=1.0-smoothstep(0.5,0.85,T); vec3 n=normalize(up-Tn.xyz*b.x-Bt*b.y); float hx=dFdx(hgt), hy=dFdy(hgt), dt_=dx.x*dy.y-dx.y*dy.x; vec2 bp=abs(dt_)>1e-14 ? vec2(hx*dy.y-hy*dx.y,hy*dx.x-hx*dy.x)/dt_/f0*0.10 : vec2(0.0); float nearK=1.0-smoothstep(500.0,3500.0,dist); bp*=min(1.0,1.2/max(length(bp),1e-3))*(0.35+0.65*rock)*mix(0.12,1.0,nearK); /* from orbit the plates are smaller than a pixel: no bumps or glints there, only specks */ n=normalize(n-Tn.xyz*bp.x-Bt*bp.y);   // the plates' own slopes, from how their height changes across the screen
    float g=dot(P.rgb,vec3(0.3,0.5,0.2)); vec3 alb=mix(vec3(0.030,0.027,0.027),vec3(0.066,0.059,0.055),a.w)*(0.6+1.1*g); float nl=max(dot(n,uSun),0.0)*smoothstep(-0.02,0.08,dot(up,uSun))*shade, sh=pow(max(dot(n,normalize(uSun+V)),0.0),mix(24.0,90.0,1.0-a.w));
    vec3 c=alb*(nl*2.0+0.10)*(0.45+0.55*hgt)+vec3(1.0,0.95,0.9)*sh*nl*rock*nearK*(0.10+0.35*(1.0-a.w)), em=lavaCol(T)*0.42;
    gEm*=1.0-cov; col=mix(col,c,cov); emit(col,em*cov); if(cov>0.9) return; } }
`;

const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), scene = new THREE.Scene(), cam = new THREE.Camera(); quad.frustumCulled = false; scene.add(quad);
const pass = (fs, uniforms) => new THREE.RawShaderMaterial({ glslVersion: THREE.GLSL3, uniforms, depthTest: false, depthWrite: false, vertexShader: 'in vec3 position; void main(){ gl_Position=vec4(position.xy,0.0,1.0); }', fragmentShader: fs });
const target = (count, type, filter, w = N) => new THREE.WebGLRenderTarget(w, N, { count, type, minFilter: filter, magFilter: filter, depthBuffer: false, generateMipmaps: false });

export function makeLava(B) {
  const { state, Deform } = B, wins = [], slots = Array.from({ length: SRC }, () => new THREE.Vector4());
  const zero = new THREE.DataTexture(new Uint8Array(4), 1, 1); zero.needsUpdate = true;
  const U = { tLv0: { value: zero }, tLv1: { value: zero }, uLvC: { value: Array.from({ length: NW }, () => new THREE.Vector4()) }, uLvT: { value: Array.from({ length: NW }, () => new THREE.Vector4()) }, uLvN: { value: 0 } };
  let atlas = null, M = null, broken = false; const _d = new V3(), _g = { h: 0, cut: 0, burn: 0 };
  function make() { // on first use: most sessions start without any lava
    const S = () => ({ value: null }); atlas = target(2, THREE.HalfFloatType, THREE.LinearFilter, N * NW); U.tLv0.value = atlas.textures[0]; U.tLv1.value = atlas.textures[1];
    M = { flux: pass(FLUX, { uB: S(), uS: S(), uF: S() }), upd: pass(UPD, { uB: S(), uS: S(), uV: S(), uF: S(), tScar: B.ground.U.tScar, uC: { value: new V3() }, uT: { value: new V3() }, uBt: { value: new V3() }, uHalf: { value: 1 }, uSeep: { value: 0 }, uSrc: { value: slots }, uSeed: { value: new THREE.Vector2() } }), disp: pass(DISP, { uB: S(), uS: S(), uV: S(), uX: { value: 0 } }) }; }
  function open(dir, half) { // a new window, or the coldest one moved here
    let w = wins.length < NW ? null : wins.reduce((p, q) => (q.last < p.last ? q : p)); if (!w) { w = { i: wins.length, bed: new Float32Array(N * N * 4), S: [0, 1].map(() => target(2, THREE.FloatType, THREE.NearestFilter)), F: [0, 1].map(() => target(1, THREE.FloatType, THREE.NearestFilter)) }; w.tex = new THREE.DataTexture(w.bed, N, N, THREE.RGBAFormat, THREE.FloatType); w.next = new Float32Array(N * N * 4); wins.push(w); }
    Object.assign(w, { c: dir.clone(), half, row: 0, ver: -1, ready: false, fresh: true, cur: 0, fcur: 0, src: [], fade: 0, last: state.t, acc: 0, seed: [rand(0, 50), rand(0, 50)] }); w.t = new V3(0, 0, 1).cross(dir); if (w.t.lengthSq() < 1e-4) w.t.set(1, 0, 0); w.t.normalize(); w.b = new V3().crossVectors(w.c, w.t); return w; }
  /** the bed, a few rows a frame, from the world's own ground as it is now */
  function sound(w, ms) {
    if (w.row === 0) { if (w.ver === Deform.version) return; w.want = Deform.version; } const t0 = performance.now(), k = SPAN / (2 * w.half * R), cell = (2 * w.half * R) / N;
    while (w.row < N) { for (let i = 0, o = w.row * N * 4; i < N; i++, o += 4) { _d.copy(w.c).addScaledVector(w.t, ((i + 0.5) / N * 2 - 1) * w.half).addScaledVector(w.b, ((w.row + 0.5) / N * 2 - 1) * w.half).normalize(); B.ground.sampleGround(_d.x, _d.y, _d.z, cell, _g); w.next[o] = clamp(_g.h, -R * 0.97, 80) * k; w.next[o + 1] = _g.cut > cell * 0.02 && _g.burn < 1.5 ? 1 : 0; w.next[o + 2] = _g.burn > 1.5 || (_g.cut < 0.01 && B.ground.isSea(_d)) ? 1 : 0; }
      w.row++; if (performance.now() - t0 > ms) break; }
    if (w.row >= N) { w.row = 0; w.ver = w.want; w.bed.set(w.next); w.tex.needsUpdate = true; w.ready = true; } }
  const draw = (r, m, t) => { quad.material = m; r.setRenderTarget(t); r.render(scene, cam); };
  return { U, wins,
    /** build the shaders ahead of the first lava */
    warm(r) { if (M || broken) return; if (!r.extensions.has('EXT_color_buffer_float')) { broken = true; return; } make(); const was = r.getRenderTarget(), one = target(1, THREE.FloatType, THREE.NearestFilter, 4), two = target(2, THREE.FloatType, THREE.NearestFilter, 4); draw(r, M.flux, one); draw(r, M.upd, two); draw(r, M.disp, atlas); r.setRenderTarget(atlas); r.setClearColor(0, 0); r.clear(true, false, false); r.setRenderTarget(was); one.dispose(); two.dispose(); },
    /** something melted a hole here. rKm: its radius. flow: how much melt runs out of its walls */
    hit(dir, rKm, flow = 1) {
      if (broken) return; const a = rKm / R; let w = null, x = 0, y = 0;
      for (const q of wins) { const z = dir.dot(q.c); if (z < 0.2) continue; const u = dir.dot(q.t) / (z * q.half), v = dir.dot(q.b) / (z * q.half); if (Math.max(Math.abs(u), Math.abs(v)) < 0.7 && a > q.half * 0.05 && a < q.half * 0.6) { w = q; x = u; y = v; } }
      if (!w) { w = open(dir, Math.tan(clamp(a * 3.1, 0.0006, 0.85))); x = y = 0; } w.last = state.t;
      const near = w.src.find(s => Math.hypot(s.x - x, s.y - y) < s.r * 0.3); if (near) { near.r = Math.max(near.r, a / w.half); near.t = Math.min(near.t, 1.5); return; } if (w.src.length >= SRC) w.src.shift(); w.src.push({ x, y, r: a / w.half * 1.15, t: 0, flow }); },
    clear() { wins.forEach(w => { w.tex.dispose(); [...w.S, ...w.F].forEach(t => t.dispose()); }); wins.length = 0; U.uLvN.value = 0; },
    /** once a frame. r: the renderer */
    update(dt, r) {
      if (!wins.length || broken) return; if (!M) { if (!r.extensions.has('EXT_color_buffer_float')) { broken = true; return; } make(); }
      const was = r.getRenderTarget(), auto = r.autoClear; r.autoClear = false; let sounded = false;
      for (const w of wins) { const live = state.t - w.last < LIFE; if (live && !sounded && (w.row || w.ver !== Deform.version)) { sounded = true; sound(w, w.ready ? 2 : 5); }
        if (!w.ready) continue; if (w.fresh) { w.fresh = false; r.setClearColor(0, 0); for (const t of [...w.S, ...w.F]) { r.setRenderTarget(t); r.clear(true, false, false); } }
        w.fade = Math.min(1, w.fade + dt * 1.5); if (!live) continue; w.acc = Math.min(w.acc + dt * 6, STEP * (MOBILE ? 4 : 6)); // it runs six times faster than life
        for (const s of w.src) s.t += dt; w.src = w.src.filter(s => s.t < 45); slots.forEach((v, i) => { const s = w.src[i]; if (s) v.set(s.x, s.y, s.r, 0.75 * s.flow * Math.min(1, s.t * 2) * Math.exp(-s.t / 11)); else v.w = 0; });
        const X = M.upd.uniforms; X.uC.value.copy(w.c); X.uT.value.copy(w.t); X.uBt.value.copy(w.b); X.uHalf.value = w.half; X.uSeep.value = 0.45; X.uSeed.value.fromArray(w.seed);
        while (w.acc >= STEP) { w.acc -= STEP; const s = w.S[w.cur], o = w.S[1 - w.cur], f = w.F[w.fcur], g = w.F[1 - w.fcur], P = M.flux.uniforms; P.uB.value = X.uB.value = w.tex; P.uS.value = X.uS.value = s.textures[0]; X.uV.value = s.textures[1]; P.uF.value = f.texture; draw(r, M.flux, g); X.uF.value = g.texture; draw(r, M.upd, o); w.cur = 1 - w.cur; w.fcur = 1 - w.fcur; }
        const D = M.disp.uniforms, s = w.S[w.cur]; D.uB.value = w.tex; D.uS.value = s.textures[0]; D.uV.value = s.textures[1]; D.uX.value = w.i * N; atlas.viewport.set(w.i * N, 0, N, N); draw(r, M.disp, atlas); }
      wins.forEach((w, i) => { U.uLvC.value[i].set(w.c.x, w.c.y, w.c.z, w.half); U.uLvT.value[i].set(w.t.x, w.t.y, w.t.z, w.ready ? w.fade : 0); }); U.uLvN.value = wins.length; r.setRenderTarget(was); r.autoClear = auto; }
  };
}
