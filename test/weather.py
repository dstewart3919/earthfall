# Saturn's rings from inside; Mars storm from orbit, inside it, dust devils; Venus lightning from the ground and from space
await steps(3); await ef("__ef.raise(6)"); await ef("__ef.Ship.arrive(__ef.WORLDS[6],'rings')"); await steps(12,1/30); await pg.wait_for_timeout(500); await steps(6,1/30); await ef('__ef.settle()'); await shot('w0')
await ef("__ef.Ship.throttle=.7"); await steps(150,1/30); await ef('__ef.settle()'); await shot('w1'); print(await ef('__ef.Ship.regime()'), await ef('__ef.Ship.speed'))
await ef("(()=>{const S=__ef.Ship,w=S.at;S.pos.z=w.C.z+.1;S.throttle=.15;S.snapCamera()})()"); await steps(20,1/30); await shot('w2')
await ef("__ef.raise(2)"); await ef("(()=>{const w=__ef.WORLDS[2];__ef.place(-16,-100,3300,w);__ef.face(w.C.clone())})()"); await steps(4); await ef('__ef.settle()'); await shot('w3')
H="((k,d)=>{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize(),t=new __ef.V3(-u.y,u.x,0).normalize();__ef.face(S.pos.clone().addScaledVector(t,-k).addScaledVector(u,d))})"
await ef("__ef.place(-13,-92,.5,__ef.WORLDS[2])"); await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize();__ef.face(S.pos.clone().add(new __ef.V3(0,0,60)).addScaledVector(u,12))})()"); await steps(70,1/30); await ef('__ef.settle()'); await shot('w4'); print('dust', await ef('JSON.stringify(__ef.Storms.now)'))
await ef("__ef.place(4,-120,.4,__ef.WORLDS[2])"); await ef(H+"(60,2)"); await steps(420,1/30); await ef('__ef.settle()'); await shot('w5'); print('dust', await ef('JSON.stringify(__ef.Storms.now)'))
await ef("__ef.raise(4)"); await ef("__ef.place(2,-128,.6,__ef.WORLDS[4])"); await ef(H+"(60,14)"); best=0
for k in range(400):
    await steps(1,1/30); b=await ef("__ef.Storms.U.uBolt.value.reduce((m,v)=>Math.max(m,v.w),0)"); v=await ef("__ef.Storms.group.children.some(m=>m.visible)")
    if b>.5 and v: await ef('__ef.settle()'); best+=1; await shot('w%d'%(5+best))
    if best==2: break
    if b>.5 and v: await steps(20,1/30)
await ef("(()=>{const w=__ef.WORLDS[4];__ef.place(-20,60,9000,w);__ef.face(w.C.clone())})()"); await steps(2)
for k in range(300):
    await steps(1,1/30)
    if await ef("__ef.Storms.U.uBolt.value.reduce((m,v)=>Math.max(m,v.w),0)")>.6: break
await ef('__ef.settle()'); await shot('w8')
