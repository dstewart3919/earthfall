# the air of every world from low down and from orbit, sun high and low
import os
O=os.environ.get('OUT','sw')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
names=await ef("JSON.stringify(__ef.WORLDS.map((w,i)=>i+':'+w.title+':'+(w.atmo??w.air??''))) "); print(names[:900])
for w in [int(x) for x in os.environ.get('W','0,3,4').split(',')]:
    for h in [float(x) for x in os.environ.get('H','12,900').split(',')]:
        r=await ef(f"""(async()=>{{const W=__ef.WORLDS[{w}],S=__ef.Ship,V=__ef.THREE.Vector3;if(W.raise)await W.raise();const s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.place.length;const lo=s-{os.environ.get('HA','55')};const d=new V(Math.cos(.2)*Math.cos(lo/57.2958),Math.cos(.2)*Math.sin(lo/57.2958),Math.sin(.2));const sc=W.s||1;S.pos.copy(W.outw(d.clone())).multiplyScalar(({h}+6371)*sc).add(W.C);S.at=W;S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,{h}>100?-420:0));S.snapCamera();return W.title}})()"""); await steps(8); await ef("__ef.settle()")
        for k in range(8): await ef("(__ef.render(),1)")
        await shot(f'{O}_{w}_{h:g}'); print(w,h,r)
