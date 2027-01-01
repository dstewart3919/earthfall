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
VAR="""window.__V=ks=>{const {M,L}=__T,by=new Map();for(const k of ks){const m=L[k][0];if(!by.has(m))by.set(m,[]);by.get(m).push(L[k])}const S=[];for(const [m,l] of by){let s=m.fragmentShader;for(const q of l.sort((x,y)=>y[1]-x[1]))s=s.slice(0,q[1])+'('+q[3]+')'+s.slice(q[2]);const v=m.clone();v.uniforms=m.uniforms;v.defines=m.defines;v.fragmentShader=s;S.push([m,v,M.get(m)])}return{go(q){S.forEach(([m,v,o])=>o.forEach(x=>x.material=q?v:m));return __T.draw()},end(){this.go(0);S.forEach(x=>x[1].dispose())}}};1"""
await ef(VAR); free=[]; txt=json.loads(await ef("JSON.stringify(__T.L.map(l=>[l[1],l[2],l[4]]))"))
for k in range(n):
    try:
        d=await ef(f"(()=>{{const v=__V([{k}]);v.go(1);const b=__T.grab(),z=__base;v.end();let d=0;for(let i=0;i<b.length;i++){{if(i%4===3)continue;d+=Math.abs(Math.sqrt(Math.max(0,Math.min(z[i],1)))-Math.sqrt(Math.max(0,Math.min(b[i],1))))*255}}return d/b.length*4/3}})()")
        if d<0.015: free.append(k)
        elif d<0.25: print('small',k,round(d,3),txt[k][2],flush=True)
    except Exception as x: print(k,'no',flush=True)
print('no change to the picture:',len(free),flush=True)
async def gain(ks): return await ef(f"(()=>{{const v=__V({ks}),R=[];v.go(1);for(let i=0;i<11;i++){{const x=v.go(0);R.push(v.go(1)/x)}}v.end();R.sort((p,q)=>p-q);return (1-R[5])*100}})()")
# calls inside calls: only the outer one is changed
free=[k for k in free if not any(j!=k and txt[j][0]<=txt[k][0] and txt[j][1]>=txt[k][1] for j in free)]
todo=[free]
while todo:
    g=todo.pop(0)
    if not g: continue
    try: x=await gain(g)
    except Exception as e: x=99
    print(len(g),'together',round(x,1),'%',(txt[g[0]][2] if len(g)==1 else ''),flush=True)
    if x>1.2 and len(g)>1: h=len(g)//2; todo+= [g[:h],g[h:]]
print('ALLDONE')
