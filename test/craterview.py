# one strike on land seen from orbit, from 60 km, and from close by at a run of distances (does a wall jump as it is refined?)
import os
O=os.environ.get('OUT','cr'); await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("""(()=>{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,s=W.sun,la=40;let best=[0,99];for(let lo=-180;lo<180;lo++){const c=Math.cos(la/57.3),q=Math.asin(c*Math.cos(lo/57.3)*s.x+c*Math.sin(lo/57.3)*s.y+Math.sin(la/57.3)*s.z)*57.3;if(Math.abs(q-30)<best[1])best=[lo,Math.abs(q-30)]}
const lo=best[0]/57.3,l=la/57.3,d=new V(Math.cos(l)*Math.cos(lo),Math.cos(l)*Math.sin(lo),Math.sin(l));window.D0=d;const c=W.Deform.add(d,90,30,W.state.t-30);c.seed=11;W.ground.invalidate(d,c.a*4);window.LO=best[0];return 1})()""")
async def go(km,h,nm):
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,d=D0.clone(),e=new V(-d.y,d.x,0).normalize(),at=d.clone().multiplyScalar(Math.cos({km}/6371)).addScaledVector(e,Math.sin({km}/6371));const S=__ef.Ship;S.pos.copy(at).multiplyScalar(6371+{h}).add(W.C);S.at=W;S.landed=false;S.speed=S.throttle=0;__ef.face(d.clone().multiplyScalar(6371-14).add(W.C));S.snapCamera();return 1}})()"""); await steps(4); await ef("__ef.settle()")
    for k in range(30): await ef("(__ef.render(),1)")
    await shot(f'{O}_{nm}')
for i,(km,h) in enumerate(((400,900),(140,60),(95,12),(70,2),(50,-8))): await go(km,h,i)
