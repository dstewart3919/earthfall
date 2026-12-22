G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(2,0.05); await shot(name)
await ef(G+"(47.45,-121.9,0.12,4.5,0.03)"); await look('k1')
await ef(G+"(30,-88,260,4.6,0.28)"); await look('k2')
await ef("__ef.Ship.pos.copy(__ef.sunPos).multiplyScalar(1-240000/1.5e6); __ef.face(__ef.sunPos)"); await steps(200); await look('k3')
await ef("__ef.setMode('destroy')"); await steps(10)
await ef("__ef.fire('cracker', new __ef.V3(-0.3,-0.8,0.5).normalize())"); await steps(250); await look('k4'); await steps(150); await look('k5')
await pg.click('#bMenu'); await pg.wait_for_timeout(600); await pg.screenshot(path='shots/k6.png'); print(await pg.inner_text('#menuMsg'))
