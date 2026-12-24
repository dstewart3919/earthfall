# the comet: from the ground, jump to it, ride round the sun, land, steer it into Mars
print(await ef("JSON.stringify([__ef.Comet.debug.nearest(),__ef.Comet.debug.r0])"))
async def wait(cond,n=300,k=6):
    for q in range(n):
        await steps(k,1/30); await pg.wait_for_timeout(12)
        if await ef(cond): return q
    return -1
async def see(name): await pg.wait_for_timeout(200); await ef('__ef.settle()'); await steps(1,1/60); await shot(name)
C="__ef.WORLDS[9]"
await steps(3); await ef("__ef.place(40.7,-74,300)"); await ef(f"__ef.face({C}.C)"); await steps(1); await ef(f"__ef.face({C}.C)"); await see('c0')
await ef(f"__ef.go('jump',{C})"); await steps(30); print('jumped',await wait("!__ef.Jump.on")); await see('c1'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.alt,document.getElementById('far').textContent,document.getElementById('bSteer').hidden])"))
await steps(60,1/30); await see('c2')
await ef("__ef.auto('return')"); await steps(300,1/30); await see('d0'); print('landed',await wait("__ef.Ship.landed",400)); await see('c3'); print(await ef("JSON.stringify([__ef.Ship.alt,document.getElementById('far').textContent])")); await ef("document.getElementById('bView').click()"); await steps(8); await see('d1'); await ef("document.getElementById('bView').click()")
await ef("__ef.Comet.debug.M=-0.02"); await steps(5); await see('c4')
await ef("__ef.auto('launch')"); await steps(400,1/30); await ef(f"__ef.face({C}.C)"); await see('c5'); print(await ef("JSON.stringify([__ef.Ship.alt,document.getElementById('far').textContent])"))
await ef("document.getElementById('bSteer').click()"); await steps(1); await shot('c6'); await ef("document.getElementById('dest').hidden=true"); await ef("__ef.steer(__ef.WORLDS[2])&&0"); print('start',await wait("!!__ef.Comet.steering()",200))
for i in range(60):
    await steps(6,1/30); await pg.wait_for_timeout(10)
    if await ef("__ef.Ship.at.name")=='mars': break
await see('c7'); print('hit',await wait("!__ef.Comet.steering()",100,2)); await steps(20,1/30); await see('c8'); await steps(120,1/30); await see('c9'); print(await ef("JSON.stringify([__ef.Ship.at.name,__ef.Ship.alt,__ef.WORLDS[2].state.integ,__ef.WORLDS[9].awake])"))
