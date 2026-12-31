# ms to draw a picture: low and fast over the sea, and under it. Only good for comparing two builds in turn
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a+79-32)%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("""(()=>{__ef.place(27,-79,0.025,__ef.WORLDS[0]);const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().cross(e);window.__f=e.multiplyScalar(Math.cos(1.2)).addScaledVector(n,Math.sin(1.2));__ef.face(S.pos.clone().addScaledVector(__f,900));S.snapCamera();return 1})()"""); await steps(60,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(40,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1200))"); await steps(30,1/30)
T="""(()=>{const gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[],J=[],S=__ef.Ship;for(let i=0;i<9;i++){HOLD;const t=performance.now();__ef.step(1,1/60);J.push(performance.now()-t);__ef.render();fin();T.push(performance.now()-t)}T.sort((a,b)=>a-b);J.sort((a,b)=>a-b);return T.slice(1,5).map(v=>v|0).join(' ')+'   script '+J[4].toFixed(1)})()"""
hold="(()=>{const S=__ef.Ship,u=S.pos.clone().normalize();S.landed=false;S.speed=V;S.throttle=1;__f.addScaledVector(u,-__f.dot(u)).normalize();S.pos.setLength(6371.025);__ef.face(S.pos.clone().addScaledVector(__f,900));return 1})()"
print('still',await ef(T.replace('HOLD','0')))
for v in ('0.16','0.48'):
    for i in range(80): await ef(hold.replace('=V','='+v)); await steps(1,1/30)
    print('jet',v,await ef(T.replace('HOLD',hold.replace('=V','='+v))))
if await ef("!!__ef.WORLDS[0].Surf.fx"):
    await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().normalize();S.speed=.16;S.throttle=1;S.pos.setLength(6371.04);__ef.face(S.pos.clone().addScaledVector(__f,900).addScaledVector(u,-500));return 1})()"); await steps(150,1/30)
    print('under',await ef("__ef.Ship.regime()"),await ef(T.replace('HOLD','0')))
