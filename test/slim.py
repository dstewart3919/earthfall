# the short ground shader for an untouched world must give the very same picture as the full one: both, in the same moment
import os
await ef("__ef.warm.then(()=>1)"); await steps(3)
V=[('low',0,40.7,-74,0.6),('hills',0,46.8,-121.8,4),('30 km',0,46,8,30),('orbit',0,30,10,900),('day orbit',0,10,-100,2500),('sea',0,20,-40,1),('night',0,30,150,300),('moon',1,5,20,1),('mars',2,-10,-60,40),('venus',4,0,10,2),('mercury',3,0,10,2),('jupiter',5,10,20,9000),('comet',9,10,20,30)]
R="""(()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,W=P.scene.width,H=P.scene.height;const T=n=>{const px=new Float32Array(4),D=[];for(let i=0;i<n;i++){r.setRenderTarget(P.scene);r.clear();g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);const a=performance.now();r.render(__ef.world,__ef.camera);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);D.push(performance.now()-a)}D.sort((a,b)=>a-b);return D[n>>1]};
const G=__ef.here().ground,was=G.pristine,ms=[];G.group.traverseVisible(m=>{if(m.isMesh)ms.push(m)});__ef.render();const read=()=>{r.setRenderTarget(P.scene);r.clear();r.render(__ef.world,__ef.camera);const b=new Float32Array(W*H*4);g.readPixels(0,0,W,H,g.RGBA,g.FLOAT,b);return b};
const a=read(),ta=T(7),keep=ms.map(m=>m.material);ms.forEach(m=>{const i=G.slim?G.slim.indexOf(m.material):-1;if(i>=0)m.material=[G.material,G.quick][i]});const b=read(),tb=T(7);ms.forEach((m,i)=>{m.material=keep[i]});
let d=0,n=0;for(let i=0;i<a.length;i++){const e=Math.abs(a[i]-b[i]);if(e>d)d=e;if(e>0.004)n++}return JSON.stringify({slim:was,ms_slim:Math.round(ta),ms_full:Math.round(tb),most:+d.toFixed(5),over:n})})()"""
seen={0}
for n,w,a,b,h in V:
    if w not in seen: await ef(f"__ef.raise({w})"); seen.add(w)
    await ef(f"(__ef.landfall(__ef.WORLDS[{w}],null),1)"); await steps(2,0.001); await ef(f"(__ef.place({a},{b},{h},__ef.WORLDS[{w}]),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(2,0.001); await ef("__ef.settle()"); await steps(1,0.001); print(f"{n:10s}",await ef(R))
await ef("(__ef.landfall(__ef.WORLDS[0],null),__ef.setMode('strike'),__ef.fire('asteroid'),1)"); await steps(100,1/30); print('after a hit, slim:',await ef("__ef.here().ground.pristine")); await ef("__ef.here().end.rebuild()"); await steps(30,1/30); print('after Rebuild, slim:',await ef("__ef.here().ground.pristine"))
