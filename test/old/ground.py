async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(1,0.1); await shot(name); print(name, await ef('JSON.stringify(__ef.info())'))
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
await ef(G+"(47.45,-121.9,0.25,1.2,0.1)"); await look('g1')
await ef(G+"(46.85,-121.76,1.5,3.0,0.2)"); await look('g2')
await ef(G+"(45.9,6.9,1.2,2.0,0.15)"); await look('g3')
await ef(G+"(36.1,-112.1,6,5.0,0.4)"); await look('g4')
