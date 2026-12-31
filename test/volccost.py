# ms to draw a picture beside a volcano. Only good for comparing two builds in turn
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-15-42)%360)+360)%360)/360;return 1})()"); await steps(2)
for la,lo,h in ((37.67,14.98,6.2),(37.735,14.99,5.9),(38.1,14.6,12)):
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.V3;__ef.place({la},{lo},1,W);const S=__ef.Ship;S.pos.normalize().multiplyScalar(6371+{h});S.landed=false;S.speed=0;S.throttle=0;const a=37.75/57.29578,o=14.995/57.29578;__ef.face(new V(Math.cos(a)*Math.cos(o),Math.cos(a)*Math.sin(o),Math.sin(a)).multiplyScalar(6376));S.landed=false;S.snapCamera();return 1}})()"""); await steps(2)
    await steps(50,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1000))"); await steps(10,1/30)
    print(la,await ef("""(()=>{const gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[];for(let i=0;i<7;i++){const t=performance.now();__ef.step(1,1/60);__ef.render();fin();T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T.slice(0,4).map(v=>v|0).join(' ')})()"""))
