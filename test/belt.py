async def r(n):
    for i in range(5): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
C="__ef.WORLDS[12]"
print(await ef(f"__ef.raise(12).then(()=>{C}.name)")); await ef(f"__ef.Ship.arrive({C})"); await steps(6); await ef('__ef.settle()'); await steps(4); await r('b0')
await ef(f"__ef.Ship.arrive({C},'belt')"); await steps(60,1/30); await r('b1'); await steps(400,1/30); await r('b2'); print(await ef("JSON.stringify([__ef.Ship.speed,__ef.Ship.alt,__ef.Belt.room(__ef.Ship.pos)])"))
a=await ef("(()=>{const r=__ef.Belt.aim(__ef.Ship.pos,__ef.Ship.f);if(!r)return null;__ef.Ship.q.setFromRotationMatrix(new __ef.THREE.Matrix4().lookAt(new __ef.V3(),__ef.Belt.placeOf(r,new __ef.V3()).sub(__ef.eye),__ef.Ship.u));__ef.Ship.axes();__ef.Belt.shoot(__ef.Ship,r);return [r.s,r.l]})()"); print('aim',a)
await steps(55,1/30); await r('b3'); await steps(40,1/30); await r('b4')
await ef("__ef.Ship.throttle=0;document.getElementById('bRock').click()"); 
for i in range(200):
    await steps(10,1/30)
    if await ef("!!__ef.Ship.rock"): break
print('down',i,await ef("JSON.stringify([__ef.Ship.aimRock&&__ef.Ship.aimRock.s,__ef.Ship.regime()])")); await steps(60,1/30); await r('b5')
await steps(600,1/30); await r('b6')
await ef("document.getElementById('bThrow').click()"); await steps(1); await shot('b7'); await ef("document.getElementById('dest').hidden=true;__ef.hurl(__ef.WORLDS[2])&&0"); await steps(70,1/30); await r('b8'); 
for i in range(60):
    await steps(10,1/30); await pg.wait_for_timeout(30)
    if await ef("!__ef.Jump.on&&__ef.Ship.at.name=='mars'"): break
await steps(60,1/30); await r('b9'); await steps(120,1/30); await r('ba'); print(await ef("__ef.WORLDS[2].state.integ"))
