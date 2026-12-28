# the ground close up on every world, for comparing materials: P prefix, H heights in km (SW="mats=old" for the ones before)
import os, json
P=os.environ.get('P','m_'); HS=[float(h) for h in os.environ.get('H','0.25').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("(__ef.Ship.setVisible=()=>0,1)")
SPOTS={'grass':[(47,3),(40,-90),(-31,-60),(52,60),(-15,-55),(48,105),(-28,150),(5,20)],'rock':[(46.55,8.05),(39.1,-106.5),(-32.6,-70),(28,86),(-43.6,170.1),(61,-146),(42,75)],'desert':[(23,10),(33,-114),(-25,135),(40,90),(-23,-69),(20,50),(-22,16)]}
V=[('grass',0,0,0,0),('rock',0,0,0,0),('desert',0,0,0,0),('moon',1,5,20,0),('mars',2,-10,-60,0),('mercury',3,0,10,0),('venus',4,0,10,0),('ceres',12,5,10,0)]
O=os.environ.get('ONLY','')
seen={0}
for n,w,la,lo,_ in V:
    if O and n not in O: continue
    if w not in seen: await ef(f"__ef.raise({w})"); seen.add(w)
    if n in SPOTS: la,lo=json.loads(await ef(f"(()=>{{const W=__ef.WORLDS[0],r=Math.PI/180;let b=null,k=-9;for(const [a,o] of {json.dumps(SPOTS[n])}){{const c=Math.cos(a*r),u=new __ef.V3(c*Math.cos(o*r),c*Math.sin(o*r),Math.sin(a*r));const d=-Math.abs(u.dot(W.sun)-0.62);if(d>k){{k=d;b=[a,o]}}}}return JSON.stringify(b)}})()"))
    for h in HS:
        await ef(f"(__ef.landfall(__ef.WORLDS[{w}],null),1)"); await steps(2,0.001)
        # by day, on this world: turn round its pole until the sun is well up
        await ef(f"(()=>{{const W=__ef.WORLDS[{w}];let L={lo},b=-9;for(let l=-180;l<180;l+=6){{__ef.place({la},l,{h},W);const u=__ef.Ship.pos.clone().sub(W.C).normalize(),s=W.outw(W.sun.clone(),new __ef.V3());const d=-Math.abs(u.dot(s)-0.62);if({w}&&d>b){{b=d;L=l}}}}__ef.place({la},L,{h},W);const S=__ef.Ship,u=S.pos.clone().sub(W.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,-0.32).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();return 1}})()")
        await steps(1,0.0001); await ef("__ef.settle()"); await steps(2,0.0001); await ef("__ef.front.visible=false"); await shot(f"{P}{n}_{h}"); print(n,h,await ef("__ef.Ship.alt.toFixed(2)"))
