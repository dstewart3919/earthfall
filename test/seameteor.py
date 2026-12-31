# a meteor and blaster shots into the near sea. OUT=prefix
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); O=os.environ.get('OUT','')
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-(-79)-32)%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("""(()=>{__ef.place(27,-79,1.6,__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),f=e.addScaledVector(u,-.2).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1})()"""); await steps(120,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(40,1/30); await ef("(__ef.settle(),1)")
await steps(2); await shot('sm_'+O+'0')
await ef("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas){visibility:hidden!important}/*noui*/';document.head.append(s);return 1})()")
await ef("(()=>{const p=__ef.Ship.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(p).normalize();__ef.fire('meteor',p.addScaledVector(e,14/6371).normalize());return 1})()")
for i,k in enumerate((75,60,150,240,600)):
    await steps(k,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),400))"); await steps(1); await shot(f'sm_{O}{i+1}')
    print(i+1,await ef("(()=>{const W=__ef.WORLDS[0];return JSON.stringify([+W.Surf.near.toFixed(2),W.ground.calmSea(),W.ground.U.uWvN.value,W.ground.U.uSeaOn.value,W.Deform.list.map(c=>[+c.r.toFixed(1),+c.depth.toFixed(2),!!c.sea])])})()"))
