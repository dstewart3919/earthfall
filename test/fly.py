await steps(3); await ef("__ef.raise(1)"); await ef("__ef.place(30,-60,500)"); await ef("__ef.go('fly',__ef.WORLDS[1])")
for i in range(200):
    await steps(15,1/30); await pg.wait_for_timeout(5)
    if not await ef("__ef.Ship.auto"): break
print(i*.5,'s',await ef("[__ef.Ship.at.name,__ef.Ship.alt,__ef.Ship.speed]"))
await ef("__ef.auto('return')")
for i in range(400):
    await steps(15,1/20); await pg.wait_for_timeout(5)
    if await ef("__ef.Ship.landed"): break
print(i*.75,'s',await ef("[__ef.Ship.at.name,__ef.Ship.alt,__ef.WORLDS[1].sun.dot(__ef.WORLDS[1].home)]")); await ef("__ef.settle()"); await steps(3); await shot('y0')
await ef("__ef.face(__ef.WORLDS[0].C)"); await steps(3); await shot('y1')
await ef("__ef.Clock.rate=21600"); await steps(300,1/30); print(await ef("[__ef.Ship.landed,__ef.Ship.alt,__ef.date?1:0]")); await ef("__ef.Clock.rate=1"); await steps(3); await shot('y2')
await ef("__ef.visit('Tau Ceti','rock')"); await steps(5); await ef("__ef.auto('return')")
for i in range(500):
    await steps(15,1/20); await pg.wait_for_timeout(5)
    if await ef("__ef.Ship.landed"): break
print('exo landed',i,await ef("[__ef.Ship.landed,__ef.Ship.alt]")); await ef("__ef.settle()"); await steps(3); await shot('y3'); await ef("document.getElementById('bView').click()"); await steps(10); await shot('y4'); await ef("document.getElementById('bView').click()"); await ef("__ef.setMode('strike')"); await steps(10); await ef("__ef.settle()"); await shot('y5')
