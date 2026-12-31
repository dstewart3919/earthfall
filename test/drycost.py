# ms to draw the ground of the other worlds from several heights. Only good for comparing two builds in turn
await ef("__ef.warm.then(()=>1)"); await steps(3)
for n in ('mars','moon','venus'):
    await ef(f"(async()=>{{await __ef.raise(__ef.WORLDS.findIndex(w=>w.name==='{n}'));return 1}})()"); await steps(2)
    for a,d in ((.3,.2),(5,.4),(60,.6),(400,.9)):
        await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{n}'),V=__ef.V3,S=__ef.Ship;__ef.place(12,Math.atan2(W.sun.y,W.sun.x)*57.3-40,{a},W);S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=W.outw(new V(0,0,1)).cross(u).normalize().addScaledVector(u,-{d}).normalize();__ef.face(S.pos.clone().addScaledVector(e,900));S.snapCamera();return 1}})()""")
        await steps(30,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(15,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),800))"); await steps(6,1/30)
        print(n,a,await ef("""(()=>{const gl=document.querySelector('canvas').getContext('webgl2'),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[];for(let i=0;i<7;i++){const t=performance.now();__ef.step(1,1/60);__ef.render();fin();T.push(performance.now()-t)}T.sort((a,b)=>a-b);return T.slice(0,3).map(v=>v|0).join(' ')})()"""))
