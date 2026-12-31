# big hits on the sea and on a coast, seen from orbit and from low down. OUT=prefix
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); O=os.environ.get('OUT','')
D="((la,lo)=>new __ef.V3(Math.cos(la/57.29578)*Math.cos(lo/57.29578),Math.cos(la/57.29578)*Math.sin(lo/57.29578),Math.sin(la/57.29578)))"
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-(-80)-32)%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("__ef.setMode('strike')"); await ef("__ef.view('near',28,-79)"); await steps(3)
await ef(f"__ef.fire('meteor',{D}(28.2,-80.4))"); await ef(f"__ef.fire('asteroid',{D}(27.5,-73))"); await steps(200); await ef('__ef.settle()'); await steps(1); await shot('se_'+O+'0')
await steps(500); await ef('__ef.settle()'); await steps(1); await shot('se_'+O+'1')
await ef("__ef.setMode('flight')"); await steps(3)
async def look(n,la,lo,A,hd,dip):
    await ef(f"""(()=>{{__ef.place({la},{lo},{A},__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),no=u.clone().cross(e),h={hd}*Math.PI/180,f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(60,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(3,1/30); await shot('se_'+O+n)
    print(n,await ef("(()=>{const S=__ef.WORLDS[0].Surf;return JSON.stringify([S&&S.near,__ef.WORLDS[0].ground.calmSea&&__ef.WORLDS[0].ground.calmSea(),__ef.Ship.alt])})()"))
await look('2',27.2,-79.2,3,0,.25)
await look('3',26.2,-77.0,6,75,.25)
await look('4',28.0,-79.6,1.2,300,.12)
