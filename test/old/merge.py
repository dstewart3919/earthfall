import json
async def info(): return json.loads(await ef('JSON.stringify(__ef.info())'))
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(2,0.05); await shot(name)
await steps(3)
await ef("__ef.setMode('destroy')"); await pg.wait_for_timeout(1000)
fr = pg.frame(url=lambda u: 'worldshatter' in u)
await fr.wait_for_function('window.__ws', timeout=120000)
await fr.evaluate('__ws.step(5)')
c = await fr.evaluate('__ws.center()')
# gold bore, an asteroid, and a laser sweep that starts fires
await fr.evaluate(f'__ws.select(0,2); __ws.down({c[0]-30},{c[1]-20})')
for i in range(12): await fr.evaluate('__ws.step(30)')
await fr.evaluate(f'__ws.up(); __ws.select(2,0); __ws.down({c[0]+60},{c[1]+40}); __ws.up()'); await fr.evaluate('__ws.step(240)')
await fr.evaluate('__ws.render()'); await pg.screenshot(path='shots/g0.png')
print('ws mass', await fr.evaluate('__ws.mass()'), await fr.evaluate('JSON.stringify(__ws.fire())'))
import time; t=time.time()
await fr.evaluate('document.getElementById("bWorlds").click()'); await pg.wait_for_timeout(500)
print('back in', await ef('__ef.state.mode'), 'took', round(time.time()-t,1), 's', await info())
await ef("__ef.place(10,10,9000); __ef.face(new __ef.V3(0,0,0))"); await look('g1')
# find the deepest point and go look at it
d = await ef("(()=>{let best=0,bd=null;for(let la=-80;la<=80;la+=2)for(let lo=-180;lo<180;lo+=2){const v=new __ef.V3(Math.cos(la*Math.PI/180)*Math.cos(lo*Math.PI/180),Math.cos(la*Math.PI/180)*Math.sin(lo*Math.PI/180),Math.sin(la*Math.PI/180));const h=__ef.Earth.groundAt(v);if(h<best){best=h;bd=[la,lo]}}return [best,bd]})()")
print('deepest', d)
la,lo=d[1]
await ef(G+f"({la+9},{lo},{-d[0]*0.25+300},3.14,0.75)"); await look('g2')
await ef(G+f"({la+3},{lo},40,3.14,0.3)"); await look('g3'); print(await info())
await pg.click('#bMenu'); await pg.wait_for_timeout(700); await pg.screenshot(path='shots/g4.png')
