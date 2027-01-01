# the land's materials from the picture that was painted, against worked out in every pixel: same frame, both ways
import os
O=os.environ.get('OUT','kp'); only=os.environ.get('ONLY','').split(',')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("""(window.kept=k=>{const v=__ef.Ship.at.ground.U.uRvK.value;if(k){delete v.x;v.x=1}else Object.defineProperty(v,'x',{get:()=>0,set(){},configurable:true})},
window.T=()=>{const gl=__ef.renderer.getContext(),f=new Float32Array(4),P=__ef.Post,go=()=>{__ef.renderer.setRenderTarget(P.scene);__ef.renderer.clear();gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,f);const t=performance.now();__ef.renderer.render(__ef.world,__ef.camera);gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,f);return performance.now()-t},A=[],B=[];for(let i=0;i<5;i++){kept(1);A.push(go());kept(0);B.push(go())}kept(1);const m=x=>+x.sort((a,b)=>a-b)[2].toFixed(0);return [m(A),m(B)]},1)""")
V=[('alps',46.4,8.0,4.5,0.2,60),('fields',48.5,2.0,0.5,0.15,60),('low',44,-93,0.08,0.05,30),('wood',47.5,-122,1.2,0.4,90),('sierra',36.6,-118.3,3,0.3,200),('l20',40,-100,20,0.5,60),('l60',45,8,60,0.6,30),('down',46.4,8,4.5,3,60),('desert',24,10,1,0.2,60)]
for n,la,lo,h,dip,az in V:
    if only!=[''] and n not in only: continue
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-45)%360)+360)%360)/360;__ef.place({la},{lo},{h});const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),N=W.outw(new V(0,0,1)),E=N.clone().cross(p).normalize(),no=p.clone().cross(E),b={az}/57.3;__ef.face(S.pos.clone().addScaledVector(no.multiplyScalar(Math.cos(b)).addScaledVector(E,Math.sin(b)).addScaledVector(p,{-dip}).normalize(),900));S.snapCamera();return 1}})()""")
    await steps(6); await ef("__ef.settle()"); await steps(2)
    k=0
    for k in range(150):
        r=await ef("(__ef.LandCache.stats.points=0,__ef.render(),[__ef.LandCache.stats.points,__ef.WORLDS[0].ground.Kept.waiting])")
        if r==[0,0]: break
        if k in(100,101,102,140): print(k,r,await ef("JSON.stringify([__ef.WORLDS[0].ground.Kept.L.map(l=>[l.k,l.x0,l.x1,l.y0,l.y1]),__ef.LandCache.stats.short,__ef.WORLDS[0].ground.stats.building,__ef.WORLDS[0].ground.U.uShC.value.toArray()])"))
    t=await ef("T()"); sh=await ef("""(()=>{const g=__ef.renderer.getContext();return 1})()""")
    await ef("kept(1)"); await shot(f'{O}_{n}_t'); await ef("kept(0)"); await shot(f'{O}_{n}_s'); await ef("kept(1)")
    print(n,'frames to paint',k,'ms kept/live',t,await ef("JSON.stringify([__ef.WORLDS[0].ground.U.uRvK.value.y,__ef.WORLDS[0].ground.Kept.L.map(l=>[l.k,l.x1-l.x0,l.y1-l.y0]),__ef.LandCache.stats])"),flush=True)
