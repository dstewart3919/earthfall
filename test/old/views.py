async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(1,0.1); await shot(name); print(name, await ef('JSON.stringify(__ef.info())'))
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
await ef(G+"(47.45,-121.9,0.3,1.2,0.12)"); await look('v1')
await ef(G+"(46.85,-121.76,2.5,4.4,0.1)"); await look('v2')
await ef(G+"(47.45,-121.9,13,4.4,0.02)"); await look('v3')
await ef(G+"(40,-100,420,3.6,0.5)"); await look('v4')
await ef("__ef.place(25,-95,11000); __ef.face(new __ef.V3(0,0,0))"); await look('v5')
await ef("__ef.Ship.pos.copy(__ef.sunPos).multiplyScalar(1-300000/1.5e6); __ef.face(__ef.sunPos)"); await steps(30); await look('v6')
