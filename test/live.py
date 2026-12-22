G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
await pg.click('#bMenu'); await pg.wait_for_timeout(1500); print(await pg.inner_text('#menuMsg'))
await pg.click('#mSat'); await pg.wait_for_timeout(4000); print('menu:', await pg.inner_text('#menuMsg'), '| credit:', await pg.inner_text('#credit'))
async def look(name, lat,lon,alt,brg,down, waits=14):
    await ef(G+f"({lat},{lon},{alt},{brg},{down})")
    for i in range(waits): await steps(1,0.02); await pg.wait_for_timeout(700)
    await shot(name); print(name, await ef('JSON.stringify(__ef.info())'))
await look('l1',30,-100,9000,0,0.99)
await look('l2',46.85,-121.76,40,3.14,0.7)
await look('l3',46.9,-121.6,3.5,4.2,0.12,22)
await look('l4',47.6,-122.33,1.2,0.3,0.3,22)
