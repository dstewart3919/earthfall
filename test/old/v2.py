import json
async def info(): return json.loads(await ef('JSON.stringify(__ef.info())'))
async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(2,0.05); await shot(name)
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
await steps(3); await look('n0'); print(await info())
await ef(G+"(40.72,-74.03,2.2,0.5,0.45)"); await look('n1')
await ef(G+"(40.60,-74.05,9,0.2,0.5)"); await look('n2')
await ef(G+"(40.7,-74.0,60,0,0.95)"); await look('n3')
# the sun: far, approaching, close
for i,d in enumerate([1200000,520000,200000,110000]):
    await ef(f"__ef.Ship.pos.copy(__ef.sunPos).multiplyScalar(1-{d}/1.5e6); __ef.face(__ef.sunPos)"); await steps(120); await look(f's{i}')
# destroy mode in the frame
await ef("__ef.setMode('destroy')"); await pg.wait_for_timeout(1000)
fr = pg.frame(url=lambda u: 'worldshatter' in u)
await fr.wait_for_function('window.__ws', timeout=120000)
print('frame state', await fr.evaluate('JSON.stringify(__ws.state())'), await fr.evaluate('document.getElementById("wName").textContent'))
await fr.evaluate('__ws.step(5); __ws.render()'); await pg.screenshot(path='shots/w1.png')
await fr.evaluate('__ws.shatter()'); await fr.evaluate('__ws.step(300); __ws.render()'); await pg.screenshot(path='shots/w2.png')
await pg.wait_for_timeout(300); print('host after destroy:', (await info())['phase'])
await fr.evaluate('document.getElementById("bWorlds").click()'); await pg.wait_for_timeout(300)
print('mode', await ef('__ef.state.mode')); await steps(200); await look('w3'); print((await info())['phase'])
