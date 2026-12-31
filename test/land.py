# the land from low down and from higher up. P=places  A=altitude over the ground, km  DIP  OUT=prefix  SUN=hours of angle  UP=1: write the height profile
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
C={'alps':(46.2,7.9,150),'himalaya':(27.6,86.9,10),'andes':(-32.9,-69.6,300),'rockies':(39.4,-105.6,280),'canyon':(36.1,-112.1,90),'rhine':(50.75,7.12,320),'nile':(25.9,32.6,20),'amazon':(-3.4,-60.6,80),'mississippi':(31.6,-91.4,190),'sahara':(24.5,6.5,60),'plains':(44.0,-100.6,90),'yosemite':(37.7,-119.6,70),'fjord':(61.1,7.0,280),'hudson':(41.4,-74.0,10),'ganges':(25.4,83.2,80),'congo':(-1.0,18.2,220),'lena':(62.2,130.0,10),'japan':(36.2,137.8,200),'mississippi2':(38.75,-90.2,340),'yangtze':(30.9,110.6,90)}
SUN=os.environ.get('SUN','42')
for n in (os.environ.get('P') or ','.join(C)).split(','):
    la,lo,hd=C[n]; A=float(os.environ.get('A','.6')); dip=float(os.environ.get('DIP','.22'))
    await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-({SUN}))%360)+360)%360)/360;return 1}})()"); await steps(2)
    await ef(f"""(()=>{{__ef.place({la},{lo},{A},__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),no=u.clone().cross(e),h={hd}*Math.PI/180,f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(2)
    await steps(50,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1200))"); await steps(20,1/30); await shot('ld_'+os.environ.get('OUT','')+n)
    print(n,await ef("(()=>{const S=__ef.Ship,W=__ef.WORLDS[0],R=W.River;return JSON.stringify([+S.alt.toFixed(3),+(S.pos.length()-6371).toFixed(3),R&&R.debug?R.debug():0])})()"))
