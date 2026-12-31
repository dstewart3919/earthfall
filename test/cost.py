# ms to draw a picture (software drawing, so only good for comparing two builds in turn). P=places from shore.py, A=km
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
for name,la,lo,hd,A,dip in [('ny',40.7,-74.0,180,1.2,.25),('beach',27.20,-80.20,90,.18,.35),('sea',27.0,-78.5,90,.3,.2),('sea8',27.0,-78.5,90,8,.5),('land',44.0,-100.0,90,.4,.2),('orbit',27,-60,90,900,1.2)]:
    await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-32)%360)+360)%360)/360;return 1}})()"); await steps(2)
    await ef(f"""(()=>{{__ef.place({la},{lo},{A},__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),no=u.clone().cross(e),h={hd}*Math.PI/180,f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(2)
    await steps(50,1/30); await ef("new Promise(r=>{let n=0;const f=()=>{const S=__ef.WORLDS[0].Surf;if(!S||S.U.tWa.value||n++>30)r(1);else{__ef.step(8,1/30);setTimeout(f,200)}};f()})")
    await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1200))"); await steps(40,1/30)
    print(name,await ef("""(()=>{const gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[];for(let i=0;i<9;i++){const t=performance.now();__ef.step(1,1/60);__ef.render();fin();T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T.slice(1,5).map(v=>v|0).join(' ')})()"""))
