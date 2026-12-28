import os
P=os.environ.get('P','c')
async def m(n,s=3,k=30):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
    await pg.wait_for_timeout(60); await ef("__ef.mapFrame(0.001)"); await pg.screenshot(path='shots/'+n+'.png',clip={'x':350,'y':120,'width':400,'height':300})
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500)
await ef("__ef.openMap()"); await m(P+'x',.4,6)
for j,nm in enumerate(os.environ.get('NAMES','Saturn,Jupiter,Earth,Mars,Sun,Comet').split(',')):
    await ef(f"(()=>{{const f=document.getElementById('mapFind');f.value='{nm}';f.dispatchEvent(new Event('change'))}})()"); await m(P+'y',3,30)
    await ef("[...document.querySelectorAll('#mapGo button')].pop().click()"); await ef("document.getElementById('mapCard').hidden=true"); await m(f'{P}{j}',5,50); print(nm, await ef("__ef.Galaxy.Map.S"))
