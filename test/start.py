# what the game starts with, and a climb from it to space. Pictures st_*
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),4000))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(3); await shot('st_0')
for i,a in enumerate((.4,3,14,60,300,2500)):
    await ef(f"(()=>{{const S=__ef.Ship,W=__ef.WORLDS[0];__ef.place(40.9,-74.05,{a},W);S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().cross(e),f=n.multiplyScalar(.8).addScaledVector(e,-.6).addScaledVector(u,-{[.2,.4,.6,.9,1.3,2.5][i]}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.snapCamera();return 1}})()"); await steps(40,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(5,1/30); await shot(f'st_{i+1}')
