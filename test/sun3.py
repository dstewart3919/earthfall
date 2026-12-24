# the comet sent into the sun, with the ship behind it
C="__ef.WORLDS[9]"
async def wait(cond,n=300,k=6):
    for q in range(n):
        await steps(k,1/30); await pg.wait_for_timeout(8)
        if await ef(cond): return q
    return -1
await steps(3); await ef("__ef.place(40.7,-74,300)"); await ef(f"__ef.go('jump',{C})"); await steps(30); await wait("!__ef.Jump.on"); await ef("__ef.steer(__ef.WORLDS[10])&&0"); print('start',await wait("!!__ef.Comet.steering()"))
print('near',await wait("__ef.Ship.at.star",120,3)); await steps(20,1/30); await shot('k0'); print('hit',await wait("!__ef.Comet.steering()",200,2)); await steps(45,1/30); await shot('k1'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.alt])"))
await ef("__ef.setMode('strike')"); await steps(5); print(await ef("document.getElementById('integ').textContent")); await ef("__ef.setMode('flight')"); await steps(3)
