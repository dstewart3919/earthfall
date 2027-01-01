# the clouds' own pass over cloudy places: ms, and the picture. Places are looked for in the cloud map
import os,json
O=os.environ.get('OUT','ct')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
P=[(50,-30),(-52,20),(5,-25),(38,-42),(-10,-5),(25,-50)]
for la,lo in [P[int(i)] for i in os.environ.get('P','0,1,2,3').split(',')]:
  for h,up in [(1,120),(6,0),(14,-60),(60,-250),(250,-420)]:
    if os.environ.get('H') and str(h) not in os.environ['H'].split(','): continue
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-35)%360)+360)%360)/360;__ef.place({la},{lo},{h});S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,{up}));S.snapCamera();return 1}})()"""); await steps(4,1/60); await ef("__ef.settle()")
    for k in range(int(os.environ.get('FR','24'))): await ef("(__ef.render(),1)")
    r=await ef("""(()=>{const r=__ef.renderer,g=r.getContext(),px=new Float32Array(4),P=__ef.Post,o=r.render.bind(r);const sync=()=>{const t=r.getRenderTarget();if(t&&t.isWebGLRenderTarget&&t.textures.length<9)g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);else g.finish()};const T=[],F=[];for(let i=0;i<9;i++){let c=0;const f=performance.now();r.render=(s,k)=>{const m=s.children&&s.children.length===1&&s.children[0].material;if(m&&(m===P.cloud||(P.cloudMaps||[]).includes(m))){sync();const t=performance.now();o(s,k);sync();c+=performance.now()-t}else o(s,k)};__ef.render();r.setRenderTarget(P.lit);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);r.setRenderTarget(null);T.push(c);F.push(performance.now()-f)}r.render=o;const m=x=>+x.sort((a,b)=>a-b)[4].toFixed(1);return JSON.stringify({clouds:m(T),frame:m(F)})})()"""); await shot(f'{O}_{la}_{lo}_{h}'); print(la,lo,h,r,flush=True)
