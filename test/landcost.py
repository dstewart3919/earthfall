# ms to draw a picture low over different land. Only good for comparing two builds in turn. P=places from land.py
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
C={'rhine':(50.75,7.12,320),'alps':(46.2,7.9,330),'amazon':(-3.4,-60.6,80),'canyon':(36.1,-112.1,90),'sahara':(24.5,6.5,60)}
for n in (os.environ.get('P') or ','.join(C)).split(','):
    la,lo,hd=C[n]
    await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-42)%360)+360)%360)/360;return 1}})()"); await steps(2)
    await ef(f"""(()=>{{__ef.place({la},{lo},.8,__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),no=u.clone().cross(e),h={hd}*Math.PI/180,f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h)).addScaledVector(u,-.22).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(2)
    await steps(50,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1000))"); await steps(10,1/30)
    print(n,await ef("""(()=>{const gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[];for(let i=0;i<7;i++){const t=performance.now();__ef.step(1,1/60);__ef.render();fin();T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T.slice(0,4).map(v=>v|0).join(' ')})()"""))
