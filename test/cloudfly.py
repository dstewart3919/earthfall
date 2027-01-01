import os
O=os.environ.get('OUT','cv')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for h,sp in [(6,1.5),(14,3)]:
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-(-30)-35)%360)+360)%360)/360;__ef.place(50,-30,{h});S.landed=false;S.auto=null;S.throttle=.8;S.speed={sp};const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-40));S.snapCamera();return 1}})()""")
    for k in range(30): await steps(1,1/60); await ef("(__ef.render(),1)")
    await shot(f'{O}_{h}')
