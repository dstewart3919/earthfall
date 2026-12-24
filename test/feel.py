await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
F="(()=>{const f=__ef.Feel.Feel;return ['dark',f.dark,'sling',f.sling,'bend',f.bend,'shine',f.shine].map(x=>typeof x=='number'?+x.toFixed(3):x)})()"
async def face(js): await ef("(()=>{const S=__ef.Ship,V=__ef.V3,w=S.at,n=S.pos.clone().sub(w.C).normalize(),s=__ef.WORLDS[10].C.clone().sub(S.pos).normalize(),t=s.clone().addScaledVector(n,-s.dot(n)).normalize(),e=n.clone().cross(t).normalize();const d=%s;__ef.face(S.pos.clone().addScaledVector(d,1e5))})()"%js)
await ef("__ef.Shed.Shed.rime=0;__ef.landfall(__ef.WORLDS[0]);__ef.Ship.throttle=0;__ef.Ship.speed=0"); await steps(3); await ef('__ef.Shed.Shed.rime=0')
await ef("(()=>{const S=__ef.Ship,w=__ef.WORLDS[0],s=__ef.WORLDS[10].C.clone().normalize(),x=s.clone().cross(new __ef.V3(0,0,1)).normalize();S.pos.copy(w.C).addScaledVector(s.multiplyScalar(.6).addScaledVector(x,.8).normalize(),w.R*1.25)})()"); await steps(2)
await face("e.clone().addScaledVector(n,.25)"); await steps(40,1/30); await ef("__ef.Ship.lookX=.5;__ef.Ship.lookY=.75;__ef.Ship.lookT=0"); await steps(3,1/30); await shot('f0'); print(await ef(F))
await ef("__ef.Ship.lookX=__ef.Ship.lookY=0"); await face("t.clone().negate().addScaledVector(n,1.2)"); await steps(2,1/30); await shot('f1'); await steps(330,1/30); await shot('f2'); print(await ef(F))
await ef("dispatchEvent(new KeyboardEvent('keydown',{key:'a'}))"); await steps(4,1/30) 
await shot('f3'); print(await ef("[...__ef.Feel.hull.children[0].material.uniforms.uN.value].map(x=>+x.toFixed(2))")); await steps(20,1/30); await ef("dispatchEvent(new KeyboardEvent('keyup',{key:'a'}))"); await steps(3,1/30); await shot('f4')
await face("t.clone().addScaledVector(n,.35)"); await ef("__ef.Ship.speed=900;__ef.Ship.throttle=.4"); await steps(40,1/30); await shot('f5')
# swing past the earth by hand
await ef("(()=>{const S=__ef.Ship,w=__ef.WORLDS[0];S.pos.copy(w.C).add(new __ef.V3(w.R*4.5,w.R*1.55,0));__ef.face(S.pos.clone().add(new __ef.V3(-1e5,0,0)));S.throttle=1;S.speed=2000;S.stick.x=S.stick.y=0;S.auto=null;S.landed=false})()"); f0=await ef("__ef.Ship.f.toArray()"); m=0; lo=99
for i in range(170):
    await steps(6,1/30); s=await ef("[__ef.Feel.Feel.sling,__ef.Ship.pos.distanceTo(__ef.WORLDS[0].C)/6371,__ef.Ship.speed]"); m=max(m,s[0]); lo=min(lo,s[1])
    if i==25: await shot('f6')
f1=await ef("__ef.Ship.f.toArray()"); import math; print('turned',round(math.degrees(math.acos(max(-1,min(1,sum(a*b for a,b in zip(f0,f1)))))),1),'most sling',m,'closest R',lo,'end',s)
