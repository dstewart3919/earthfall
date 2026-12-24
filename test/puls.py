async def r(n):
    for i in range(4): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
P="__ef.WORLDS.find(w=>w.name=='pulsar')"
await ef(f"__ef.Ship.arrive({P})"); await steps(10); await r('q0'); await steps(12,1/20); await r('q1'); 
m=0
for i in range(64):
    await steps(1,1/20); k=await ef(f"{P}.beat"); 
    if k>.93: break
print(k); await r('q2')
await ef(f"__ef.Ship.pos.sub({P}.C).multiplyScalar(0.05).add({P}.C);__ef.Ship.speed=0;__ef.Ship.throttle=0;__ef.Ship.snapCamera()"); await steps(3); await r('q3')
await ef(f"__ef.Ship.pos.sub({P}.C).multiplyScalar(400).add({P}.C);__ef.Ship.snapCamera()"); await steps(3); await r('q4'); print(await ef("[__ef.Ship.regime(),__ef.Ship.alt]"))
await ef("document.getElementById('bWorld').click()"); await steps(2); await ef("document.getElementById('dest').scrollTop=9999;document.getElementById('destRows').scrollTop=9999"); await r('q5')
await ef("document.getElementById('dest').hidden=true"); await ef(f"__ef.Ship.arrive({P})"); await ef(f"__ef.Ship.pos.sub({P}.C).multiplyScalar(0.05).add({P}.C);__ef.Ship.speed=0;__ef.Ship.throttle=0;__ef.Ship.snapCamera()")
hi=0
for i in range(70):
    await steps(1,1/20)
    if await ef(f"{P}.beat")>hi: hi=await ef(f"{P}.beat"); await ef("__ef.render()"); 
    if hi>.95: break
await shot('q3')
for i in range(12): await steps(1,1/20)
await r('q4')
