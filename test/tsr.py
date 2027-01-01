# the picture put together from smaller frames: standing still, flying low, turning, a blast
import os
O=os.environ.get('OUT','ts')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(la,h,e,dip):
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,s=W.sun;let best=[0,99];for(let lo=-180;lo<180;lo++){{const c=Math.cos({la}/57.3),q=Math.asin(c*Math.cos(lo/57.3)*s.x+c*Math.sin(lo/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;if(Math.abs(q-{e})<best[1])best=[lo,Math.abs(q-{e})]}}
    __ef.place({la},best[0],{h},W);const S=__ef.Ship;S.landed=false;S.speed=S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),su=s.clone().applyQuaternion(W.Q),a=su.addScaledVector(u,-su.dot(u)).normalize(),b=a.clone().cross(u);__ef.face(S.pos.clone().addScaledVector(b,100).addScaledVector(u,-100*{dip}));S.snapCamera();return 1}})()""")
    await steps(6); await ef("__ef.settle()")
print(await ef("[__ef.Post.w,__ef.Post.h,__ef.Post.W,__ef.Post.H,innerWidth,devicePixelRatio]"))
await go(40,1.2,30,0.35)
for k in range(60): await ef("(__ef.render(),1)")
await shot(f'{O}_still')
await ef("(__ef.Ship.throttle=1,1)")
for k in range(50): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(15)
await shot(f'{O}_fly')
for k in range(30): await ef("(__ef.step(1,1/60),__ef.Ship.q.multiply(new __ef.THREE.Quaternion().setFromAxisAngle(new __ef.THREE.Vector3(0,1,0),0.012)),__ef.render(),1)"); await pg.wait_for_timeout(15)
await shot(f'{O}_turn')
await ef("(__ef.Ship.throttle=0,__ef.Ship.speed=0,__ef.fire('meteor'),1)")
for k in range(150): await ef("(__ef.step(1,1/30),__ef.render(),1)")
await shot(f'{O}_hit')
await go(25,700,40,0.9)
for k in range(50): await ef("(__ef.step(1,1/60),__ef.render(),1)")
await shot(f'{O}_orbit')
