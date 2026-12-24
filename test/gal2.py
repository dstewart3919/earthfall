async def m(n,s=2.5,k=25):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
    await pg.wait_for_timeout(60); await ef("__ef.mapFrame(0.001)"); await pg.screenshot(path='shots/'+n+'.png')
async def r(n):
    for i in range(4): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(300)
await ef("__ef.openMap()"); await m('g1',3,20)
await ef("(()=>{const f=document.getElementById('mapFind');f.value='TRAPPIST-1';f.dispatchEvent(new Event('change'))})()"); await m('g2',5,40)
await ef("document.querySelector('[data-s=\"18.0\"]').click()"); await m('g3',5)
await ef("__ef.place(30,-60,300)")
await ef("__ef.Galaxy.choose(__ef.Galaxy.find('TRAPPIST-1'));document.querySelector('#mapGo button').click()"); print(await ef("[__ef.Jump.phase,__ef.Jump.name]"))
for i in range(120):
    await steps(5,1/30); await pg.wait_for_timeout(10)
    if await ef("!__ef.Jump.on"): break
print(i, await ef("JSON.stringify([__ef.Ship.at.name,__ef.Ship.at.title,__ef.Ship.regime(),__ef.Ship.alt,__ef.EXO&&1])")); await steps(20); await ef("__ef.settle()"); await steps(2); await r('g4')
await ef("__ef.auto('return')"); await steps(2000,1/20); await ef("__ef.settle()"); print(await ef("[__ef.Ship.landed,__ef.Ship.alt]")); await steps(3); await r('g5')
await ef("__ef.face(__ef.sunPos)"); await steps(3); await r('g6')
await ef("__ef.go('jump',__ef.WORLDS.find(w=>w.name=='exog'))"); 
for i in range(160):
    await steps(5,1/30); await pg.wait_for_timeout(10)
    if await ef("!__ef.Jump.on&&!__ef.Jump.wait"): break
await steps(6); await r('g7')
await ef("__ef.go('jump',__ef.WORLDS[10])")
for i in range(160):
    await steps(5,1/30); await pg.wait_for_timeout(10)
    if await ef("!__ef.Jump.on&&!__ef.Jump.wait"): break
await steps(6); await r('g8')
await ef("document.getElementById('bWorld').click()"); await steps(2); await r('g9')
