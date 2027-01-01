# the night side of the sky above the edge of the world
import os
O=os.environ.get('OUT','sb'); await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for i,(h,up) in enumerate(((450,0.15),(450,0.6),(5,0.5))):
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;if({i}==0)__ef.Clock.t+=((((s-6.6-35)%360)+360)%360)/360;if({i}==2)__ef.Clock.t+=0.45;__ef.place(46.6,6.6,{h});const S=__ef.Ship,V=__ef.THREE.Vector3;S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,1000*{up}));S.snapCamera();return 1}})()"""); await steps(80); await ef("__ef.settle()")
    for k in range(25): await ef("(__ef.render(),1)")
    await shot(f'{O}_{i}')
