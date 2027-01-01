# the map of the clouds, looked at every way: up, down, level, rolled, at dusk, after a hit
import os
O=os.environ.get('OUT','cw')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for n,(h,e,up,ha,hit) in {'up':(1,20,1000,35,0),'upslant':(3,800,700,35,0),'in':(6,1000,-30,35,0),'down':(20,1,-1000,35,0),'down80':(80,30,-1000,35,0),'down500':(500,1,-1000,35,0),'dusk':(14,1000,-60,82,0),'hi':(850,1000,-900,35,0),'hit':(60,1000,-250,35,1)}.items():
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-(-30)-{ha})%360)+360)%360)/360;__ef.place(50,-30,{h});S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,{e}).addScaledVector(p,{up}));S.snapCamera();return 1}})()"""); await steps(4,1/60); await ef("__ef.settle()")
    if hit: await ef("__ef.Wx.hit(__ef.Ship.pos.clone().normalize().add(new __ef.V3(.02,.03,0)).normalize(),60)"); await steps(40,1/30)
    for k in range(20): await ef("(__ef.render(),1)")
    await shot(f'{O}_{n}')
