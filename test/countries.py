# one hit in each kind of country, by day: what lies under it (ground/fields.js, soilOf). P=names
import os, json
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
async def near(n,back,up,k,dip=-.45,vis=True):  # stand beside the last hole. back, up: in its own radii
    r=await ef(f"""(()=>{{const S=__ef.Ship,W=S.at,F=W.ground.Fields,c=F.spots[0],V=__ef.V3,u=new V(c.x,c.y,c.z),e=new V(0,0,1).cross(u).normalize(),n=u.clone().cross(e),d=u.clone().addScaledVector(n,-c.r*{back}/6371).addScaledVector(e,c.r*{back}*.35/6371).normalize(),h=(6371+W.ground.groundAt(d))*W.s+c.r*{up}*W.s;const p=W.toWorld(d.multiplyScalar(h/W.s),new V());S.pos.copy(p);S.landed=false;S.speed=0;S.throttle=0;const t=W.toWorld(u.clone().multiplyScalar(6371+W.ground.groundAt(u)),new V());__ef.face(t);S.speed=0;S.snapCamera();return [c.r,F.list[0].cells.H.reduce((a,v,i)=>i%2?a:Math.min(a,v),0),F.list[0].cells.H.reduce((a,v,i)=>i%2?a:Math.max(a,v),0),F.list[0].km]}})()""")
    await steps(3); await ef("(__ef.settle(),1)"); await steps(2); await ef("(__ef.settle(),1)"); await steps(1); await shot(f'ct_{n}{k}'); return r
C={'meadow':(48,2),'forest':(-5,-62),'desert':(24,12),'badlands':(-25,131),'snow':(-80,40),'volcano':(19.6,-155.5),'highlands':(66,60),'colorado':(37.2,-110)}
for n in (os.environ.get('P') or ','.join(C)).split(','):
    la,lo=C[n]
    # the hour when the sun stands high there
    await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo}))%360)+360)%360)/360;return 1}})()"); await steps(2)
    await ef(f"""(()=>{{__ef.place({la},{lo},.45,__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,-.6).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(2); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(6); await ef("(__ef.settle(),1)"); await steps(1)
    await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(26,1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(9,1/30); await shot('ct_'+n); await steps(200,1/30); await ef("(__ef.settle(),1)"); await steps(1); await shot('ct_'+n+'2'); await near(n,3.4,2.6,3)
    print(n,await ef("JSON.stringify((f=>f&&[f.soil.pics.map(p=>p.layer),__ef.Ship.at.ground.landAt(f.dir)?.map(v=>+v.toFixed(2))])(__ef.Ship.at.ground.Fields.list[0]))"),await ef("window.TOOMANY.length"))
