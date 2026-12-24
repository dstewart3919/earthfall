import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.place(20,-100,9000);__ef.Ship.landed=false;__ef.Ship.throttle=0"); await steps(3); await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().normalize(),t=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(u,-1000).addScaledVector(t,350))})()"); await ef("__ef.state.integ=.0004;__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].eye.clone().normalize(),300,1)")
for k in range(500):
    await steps(3,1/30); await asyncio.sleep(.02)
    if k==110: await shot('t0')
    if await ef("__ef.state.phase")=='gone': break
t=0
for w,n in ((.6,'t1'),(1.6,'t2'),(2.1,'t3'),(2.7,'t4'),(3.6,'t5'),(6,'t6'),(12,'t7'),(18,'t8')):
    for j in range(int(round((w-t)*10))): await steps(3,1/30); await asyncio.sleep(.02)
    t=w; await shot(n); print(n,await ef("[__ef.Ship.toss?__ef.Ship.toss.t:-1,__ef.Shed.Shed.blast,__ef.Ship.glow,__ef.Ship.soot,__ef.Ship.alt]"))
