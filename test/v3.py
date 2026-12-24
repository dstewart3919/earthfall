async def r(n):
    for i in range(5): await steps(1); await ef("__ef.render()"); await pg.wait_for_timeout(100)
    await shot(n)
await ef("__ef.raise(4)"); await ef("__ef.Ship.arrive(__ef.WORLDS[4])"); await steps(8); await r('w0')
await ef("__ef.auto('return')"); await steps(1500,1/20); await ef('__ef.settle()'); print(await ef("[__ef.Ship.alt,__ef.Ship.landed]")); await r('w1')
await ef("__ef.raise(2)"); await ef("__ef.Ship.arrive(__ef.WORLDS[2])"); await ef("__ef.auto('return')"); await steps(3000,1/20); await ef('__ef.settle()'); print(await ef("[__ef.Ship.alt,__ef.Ship.landed]")); await r('w2')
await ef("__ef.timeTo('rise')"); await steps(120,1/20); await r('w3')
await ef("__ef.timeTo('night')"); await steps(120,1/20); await r('w4'); print(await ef("document.getElementById('tNow').textContent+' '+document.getElementById('tDay').textContent"))
