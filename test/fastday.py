# a day in four seconds, as on the phone: a picture every N frames, at height H
import os
O=os.environ.get('OUT','fd'); h=float(os.environ.get('H','15'))
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3;__ef.place(40,-60,{h});S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,{os.environ.get('WEST','1000')}).addScaledVector(p,0));S.snapCamera();__ef.Clock.rate=21600;return 1}})()"""); await steps(20); await ef(f"(__ef.Clock.t+={os.environ.get('T0','0')},1)")
for i in range(int(os.environ.get('NP','12'))):
    await steps(int(os.environ.get('ST','10'))); await shot(f'{O}_{i}')
