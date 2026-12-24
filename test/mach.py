await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.place(38.5,-105,4)"); await ef("(()=>{const S=__ef.Ship,w=__ef.WORLDS[0],u=S.pos.clone().normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,60));S.landed=false;S.throttle=1})()"); await steps(40,1/30); await ef("__ef.settle()"); await shot('y0'); print(await ef("__ef.Ship.camPos.distanceTo(__ef.Ship.pos)"),await ef("[__ef.Ship.speed/.34,__ef.Ship.alt,__ef.Mach.Mach.mist]"))
hist=[]; seen={}
async def hold(m,n,k=14):
    for i in range(k): await ef(f"__ef.Ship.speed={m}*.34"); await steps(1,1/30)
    await ef(f"__ef.Ship.speed={m}*.34"); await shot(n); print(n,await ef("[+(__ef.Ship.speed/.34).toFixed(2),+__ef.Mach.Mach.mist.toFixed(2),+__ef.Mach.Mach.cone.toFixed(2),+__ef.Mach.Mach.burst.toFixed(2),+__ef.Ship.alt.toFixed(1)]"))
await hold(.92,'y1',20); await hold(.985,'y2',20); await hold(1.05,'y3',3); await hold(1.08,'y4',5); await hold(1.1,'y5',9); await hold(1.5,'y6',30); await hold(3,'y7',30); await ef("__ef.Ship.boost=true"); await hold(3,'y8',30)
await ef("__ef.Ship.boost=false"); await hold(.95,'y9',4)
await ef("__ef.place(38.5,-105,200)"); await ef("__ef.Ship.throttle=.5"); await steps(20,1/30); await shot('ya'); await ef("__ef.Ship.boost=true"); await steps(30,1/30); await shot('yb'); print(await ef('[__ef.Ship.swell,__ef.Ship.burn]')); await ef("__ef.Ship.swell=1;(()=>{const S=__ef.Ship;Object.defineProperty(S,'swell',{get(){return 1},set(){},configurable:true})})()"); await steps(1,1/30); await shot('yc')
