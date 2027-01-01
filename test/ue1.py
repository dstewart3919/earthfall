# v118: the other worlds with the table, the shadows and the painted land; and a hit, a burn, a dig
import os
O=os.environ.get('OUT','ue')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(w,la,h,e,nm,dip=0.35):
    await ef(f"(async()=>{{const i=__ef.WORLDS.findIndex(w=>w.name==='{w}');await __ef.raise(i);__ef.landfall(__ef.WORLDS[i],null);return 1}})()"); await steps(10)
    await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{w}'),V=__ef.THREE.Vector3,s=W.sun;let best=[0,99];for(let lo=-180;lo<180;lo++){{const c=Math.cos({la}/57.3),q=Math.asin(c*Math.cos(lo/57.3)*s.x+c*Math.sin(lo/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;if(Math.abs(q-{e})<best[1])best=[lo,Math.abs(q-{e})]}}
    __ef.place({la},best[0],{h},W);const S=__ef.Ship;S.landed=false;S.speed=S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),su=s.clone().applyQuaternion(W.Q),a=su.addScaledVector(u,-su.dot(u)).normalize(),b=a.clone().cross(u);__ef.face(S.pos.clone().addScaledVector(b,100).addScaledVector(u,-100*{dip}));S.snapCamera();return 1}})()""")
    await steps(6); await ef("__ef.settle()")
    for k in range(120): await ef("(__ef.render(),1)")
    await shot(f'{O}_{nm}')
await go('mars',-13,1.5,20,'mars'); await go('mars',18,60,30,'mars60',0.8); await go('moon',-30,1.5,14,'moon'); await go('venus',5,2,40,'venus'); await go('earth',36,1.5,25,'e0')
await ef("(__ef.Blasters.Blaster.hold(true),1)")
for k in range(20): await steps(6); await ef("(__ef.render(),1)"); await pg.wait_for_timeout(30)
await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(60)
for k in range(60): await steps(2); await ef("(__ef.render(),1)"); await pg.wait_for_timeout(20)
await shot(f'{O}_gun'); await ef("(__ef.fire('meteor'),1)")
for k in range(40): await steps(10); await ef("(__ef.render(),1)"); await pg.wait_for_timeout(20)
await shot(f'{O}_met')
await go('earth',40,30,25,'e30',0.8)
