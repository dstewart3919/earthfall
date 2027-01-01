# brightness area by area, and the ship's shadow on itself: night, dusk, a crater, orbit, the hull in sunlight
import os
O=os.environ.get('OUT','lx'); only=os.environ.get('ONLY','').split(',')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(nm,la,h,e,dip,az,hit=0,fr=45,lo=None):
    if only!=[''] and nm not in only: return
    if lo is not None:
        for k in range(500):
            a=await ef(f"(()=>{{const s=__ef.WORLDS[0].sun,c=Math.cos({la}/57.3);const f=()=>Math.asin(c*Math.cos({lo}/57.3)*s.x+c*Math.sin({lo}/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;const a=f();__ef.Clock.t+=0.004;__ef.step(1);return [a,f()]}})()")
            if a[0]>=e>a[1]: break
    r=await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,s=W.sun;let b=[0,999];const c=Math.cos({la}/57.3);for(let q=-180;q<180;q++){{const v=Math.asin(c*Math.cos(q/57.3)*s.x+c*Math.sin(q/57.3)*s.y+Math.sin({la}/57.3)*s.z)*57.3;if(Math.abs(v-({e}))<b[1])b=[q,Math.abs(v-({e}))]}}if({'true' if lo is not None else 'false'})b=[{lo or 0},0];const lo=b[0]/57.3,l={la}/57.3;
    if({hit}){{const d=new V(c*Math.cos(lo),c*Math.sin(lo),Math.sin(l)),k=W.Deform.add(d,{hit},{hit}*.35,W.state.t-300);k.seed=11;W.ground.invalidate(d,k.a*4)}}
    __ef.place({la},b[0]-({hit}?{hit}*1.3/111/c:0),{h},W);const S=__ef.Ship;S.landed=false;S.speed=S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),su=W.sun.clone().applyQuaternion(W.Q),a=su.addScaledVector(u,-su.dot(u)).normalize(),p=a.clone().cross(u),d={hit}?new V(0,0,1).applyQuaternion(W.Q).cross(u).normalize():a.multiplyScalar(Math.cos({az}/57.3)).addScaledVector(p,Math.sin({az}/57.3));__ef.face(S.pos.clone().addScaledVector(d,100).addScaledVector(u,-100*{dip}));S.snapCamera();return b}})()""")
    await steps(25); await ef("__ef.settle()")
    for k in range(fr): await ef("(__ef.render(),1)")
    await shot(f'{O}_{nm}'); print(nm,r,flush=True)
await go('night',46.4,3,-30,0.35,20,lo=8.0)
await go('night2',36.6,1.5,-20,0.4,60,lo=-118.3)
await go('crater',36,12,14,0.55,0,30,lo=-105)
await go('crater2',44,3,12,0.75,0,12,lo=-108)
await go('dusk',46,3,3,0.25,0)
await go('hull',20,900,25,0.9,170)
await go('nightorb',20,500,-25,0.6,60)
await go('dayorb',30,400,50,0.8,60,lo=5)
