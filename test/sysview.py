import os
# the star map at the scales of a planet's surroundings, the solar system, its edge, and the nearest stars; then other stars' systems
P=os.environ.get('P','v')
async def m(n,s=3,k=30):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
    await pg.wait_for_timeout(60); await ef("__ef.mapFrame(0.001)"); await pg.screenshot(path='shots/'+n+'.png')
    if os.environ.get('CLIP'): await pg.screenshot(path='shots/'+n+'z.png',clip={'x':45,'y':150,'width':300,'height':330},scale='device')
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500); await ef("document.getElementById('tip')&&(document.getElementById('tip').style.display='none')")
await ef("__ef.openMap()"); await m(P+'x',.4,6)
G="__ef.Galaxy"
for i,S in enumerate([float(x) for x in os.environ.get('SS','6.3,8.4,9.1,9.9,10.6,13.7').split(',')]):
    await ef(f"({G}.Map.to={S},{G}.Map.hand=true,1)"); await m(f'{P}{i}',3,30); print(i,S, await ef("document.getElementById('mapScale')?document.getElementById('mapScale').textContent:''"))
for j,nm in enumerate(os.environ.get('STARS','TRAPPIST-1,55 Cancri').split(',')):
    await ef(f"(()=>{{const f=document.getElementById('mapFind');f.value='{nm}';f.dispatchEvent(new Event('change'))}})()"); await m(f'{P}s{j}',4,40)
    await ef("[...document.querySelectorAll('#mapGo button')].pop().click()"); await m(f'{P}s{j}b',5,50); print(nm, await ef(f"JSON.stringify([{G}.Map.S,{G}.Map.focus&&{G}.Map.focus.name])"))
