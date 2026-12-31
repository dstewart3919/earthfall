# the sea from many heights: A=altitudes km  P=lat,lon  TO=degrees round from the sun  DIP=how far down  SUN=hour angle. Pictures sa_*
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
la,lo=os.environ.get('P','24,-152').split(',')
await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-({os.environ.get('SUN','50')}))%360)+360)%360)/360;return 1}})()"); await steps(2)
for i,a in enumerate(os.environ.get('A','.1,2,8,15,30,90,300,1500').split(',')):
    dip=os.environ.get('DIP') or str([.12,.25,.35,.45,.5,.6,.8,1.6][min(i,7)])
    await ef(f"""(()=>{{const W=__ef.WORLDS[0];__ef.place({la},{lo},{a},W);const S=__ef.Ship,V=__ef.V3;S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),s=W.sun.clone(),e=s.addScaledVector(u,-s.dot(u)).normalize(),n=u.clone().cross(e),h={os.environ.get('TO','25')}/57.3,f=e.multiplyScalar(Math.cos(h)).addScaledVector(n,Math.sin(h)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(30,1/30)
    await ef("new Promise(r=>{let n=0;const f=()=>{const S=__ef.WORLDS[0].Surf;if(!S||S.U.tWa.value||n++>40)r(1);else{__ef.step(8,1/30);setTimeout(f,200)}};f()})"); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(12,1/30); await shot(f"sa_{os.environ.get('OUT','')}{i}")
