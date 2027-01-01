# fine shadows: the ground from low down and the hull, with and without (SW=contact=off), low sun
import os
O=os.environ.get('OUT','ct'); only=os.environ.get('ONLY','').split(',')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(nm,w,la,lo,h,e,dip,az):
    if only!=[''] and nm not in only: return
    if w!='earth': await ef(f"(async()=>{{const i=__ef.WORLDS.findIndex(w=>w.name==='{w}');await __ef.raise(i);__ef.landfall(__ef.WORLDS[i],null);return 1}})()"); await steps(10)
    if w=='earth':
        for k in range(500):
            a=await ef(f"(()=>{{const s=__ef.WORLDS[0].sun,c=Math.cos({la}/57.3);const f=()=>Math.asin(c*Math.cos({lo}/57.3)*s.x+c*Math.sin({lo}/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;const a=f();__ef.Clock.t+=0.004;__ef.step(1);return [a,f()]}})()")
            if a[0]>=e>a[1]: break
    r=await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{w}'),V=__ef.THREE.Vector3;let lo={lo};if('{w}'!=='earth'){{const s=W.sun;let b=[0,99];for(let q=-180;q<180;q++){{const c=Math.cos({la}/57.3),v=Math.asin(c*Math.cos(q/57.3)*s.x+c*Math.sin(q/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;if(Math.abs(v-{e})<b[1])b=[q,Math.abs(v-{e})]}}lo=b[0]}}
    __ef.place({la},lo,{h},W);const S=__ef.Ship;S.landed=false;S.speed=S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),su=W.sun.clone().applyQuaternion(W.Q),a=su.addScaledVector(u,-su.dot(u)).normalize(),b=a.clone().cross(u),d=a.multiplyScalar(Math.cos({az}/57.3)).addScaledVector(b,Math.sin({az}/57.3));__ef.face(S.pos.clone().addScaledVector(d,100).addScaledVector(u,-100*{dip}));S.snapCamera();return 1}})()""")
    await steps(6); await ef("__ef.settle()")
    for k in range(int(os.environ.get("FR","110"))): await ef("(__ef.render(),1)")
    await shot(f'{O}_{nm}'); print(nm,flush=True)
await go('desert','earth',24,10,0.35,14,0.4,70)
K="__ef.WORLDS[0].ground.Kept"
info=f"(()=>{{const k={K};return JSON.stringify([k.waiting,k.L,__ef.LandCache.stats])}})()"
print(await ef(info))
await ef(f"({K}.clear(),1)")
for k in range(110): await ef("(__ef.render(),1)")
await shot(O+'_clear'); print((await ef(info))[:600])
await ef("(__ef.WORLDS[0].ground.U?__ef.WORLDS[0].ground.U.uShC&&1:0)")
await ef(f"({K}.draw=()=>{K}.off(),1)")
for k in range(25): await ef("(__ef.render(),1)")
await shot(O+'_live')
