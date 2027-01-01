import os
la,lo,h=[float(x) for x in os.environ.get('AT','36.6,-118.3,1.5').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef(f"(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-65)%360)+360)%360)/360;__ef.place({la},{lo},{h});__ef.Ship.landed=false;const S=__ef.Ship,V=__ef.THREE.Vector3,p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();S.speed=S.throttle=0;__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-500));S.snapCamera();return 1}})()"); await steps(6); await ef("__ef.settle()")
for i in range(12):
    print(i,await ef("(()=>{const t=[];for(let i=0;i<20;i++){const a=performance.now();__ef.render();__ef.renderer.getContext().finish();t.push(performance.now()-a)}const g=__ef.WORLDS[0].ground,K=g.Kept;t.sort((a,b)=>a-b);return JSON.stringify([t[10]|0,t[19]|0,g.U.uRvK.value.w,K.stats?K.stats:0,K.L.map(l=>l.lit.size),K.waiting])})()"),flush=True)
await shot(os.environ.get('OUT','lc'))
