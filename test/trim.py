# which calls of a world's shader are worth their price? After "A System for Rapid, Automatic Shader Level-of-Detail" (He, Foley, Tatarchuk,
# Fatahalian 2015): every look-up in main() is replaced by a plain number, one at a time; time and picture are measured against the whole one.
# V=world:km:lat:lon  UP=how far down it looks  ONLY=main|all  N=pairs
import os,json
i,h,la,lo=os.environ['V'].split(':')
await steps(3); await ef("__ef.warm.then(()=>1)")
if i!='0': await ef(f"__ef.raise({i})")
await ef(f"""(()=>{{const W=__ef.WORLDS[{i}],S=__ef.Ship,V=__ef.THREE.Vector3;if({i}===0){{const s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-50)%360)+360)%360)/360;__ef.place({la},{lo},{h})}}else{{const d=new V(.6,.7,.35).normalize();S.pos.copy(W.C).addScaledVector(d,W.R+{h});S.at=W}}S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=new V(0,0,1).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,{os.environ.get('UP','-350')}));S.snapCamera();return 1}})()"""); await steps(6,1/60); await ef("__ef.settle()")
for k in range(100 if i=='0' else 10): await ef("(__ef.render(),1)")
print(await ef("""(()=>{const P=__ef.Post,r=__ef.renderer,g=r.getContext(),f=new Float32Array(4),M=new Map(),C={vno:'0.5',vno4:'vec4(0.5)',rnd3:'vec3(0.5)',cloudShade:'1.0',landShade:'1.0',texture:'vec4(0.5)',textureLod:'vec4(0.5)',texture2D:'vec4(0.5)',triG:null,triE:'vec4(0.5)'};
__ef.world.traverseVisible(o=>{const m=o.material;if(m&&m.fragmentShader&&m.fragmentShader.length>9000&&o.isMesh){if(!M.has(m))M.set(m,[]);M.get(m).push(o)}});
const sync=()=>{r.setRenderTarget(P.scene);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,f)};const draw=()=>{r.setRenderTarget(P.scene);r.clear();sync();const s=performance.now();r.render(__ef.world,__ef.camera);sync();return performance.now()-s};
const grab=()=>{const w=P.w,h=P.h,b=new Float32Array(w*h*4);r.setRenderTarget(P.scene);g.readPixels(0,0,w,h,g.RGBA,g.FLOAT,b);return b};
const L=[];for(const [m,os] of M){const s=m.fragmentShader,from=s.lastIndexOf('void main()'),re=/\\b(vno4?|rnd3|cloudShade|landShade|texture(?:Lod|2D)?|triE)\\(/g;re.lastIndex=0;let q;while((q=re.exec(s))){if(/(float|vec[234]|sampler\\w+)\\s$/.test(s.slice(q.index-12,q.index)))continue;let d=0,e=q.index+q[0].length-1;for(;e<s.length;e++){if(s[e]==='(')d++;else if(s[e]===')'&&--d===0)break}L.push([m,q.index,e+1,C[q[1]],s.slice(q.index,Math.min(e+1,q.index+70))])}}
window.__T={M,L,draw,grab,sync};draw();window.__base=grab();return JSON.stringify([L.length,[...M].map(([m,o])=>[m.name,o.length,m.fragmentShader.length]),draw()])})()"""),flush=True)
n=await ef("__T.L.length"); a0,a1=[int(x) for x in os.environ.get('RANGE',f'0,{n}').split(',')]
for k in ([int(x) for x in os.environ['LIST'].split(',')] if os.environ.get('LIST') else range(a0,min(a1,n))):
    try: print(k,await ef(f"""(()=>{{const {{M,L,draw,grab}}=__T,[m,a,e,c,t]=L[{k}],s=m.fragmentShader,v=m.clone();v.uniforms=m.uniforms;v.defines=m.defines;v.fragmentShader=s.slice(0,a)+'('+c+')'+s.slice(e);v.name=m.name+'t';const os=M.get(m),go=q=>{{os.forEach(o=>o.material=q?v:m);return draw()}};go(1);const b=grab(),z=__base;let d=0,o=0;for(let i=0;i<b.length;i++){{if(i%4===3)continue;const x=Math.abs(Math.sqrt(Math.max(0,Math.min(z[i],1)))-Math.sqrt(Math.max(0,Math.min(b[i],1))))*255;d+=x;if(x>6)o++}}const R=[];for(let i=0;i<{os.environ.get('N','5')};i++){{const x=go(0);R.push(go(1)/x)}}go(0);v.dispose();R.sort((p,q)=>p-q);return [+((1-R[R.length>>1])*100).toFixed(1)+'%','mean '+(d/b.length*4/3).toFixed(3),'over6 '+(o/b.length*400/3).toFixed(2)+'%',t].join(' | ')}})()"""),flush=True)
    except Exception as x: print(k,'no',str(x)[:80],flush=True)
print('ALLDONE')
