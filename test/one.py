import json
async def info(): return json.loads(await ef('JSON.stringify(__ef.info())'))
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
async def look(name):
    await steps(1,0); await ef('__ef.settle()'); await steps(2,0.02); await shot(name)
await steps(3)
# fly low near New York and drop a rock ahead
await ef(G+"(40.95,-74.6,3,2.2,0.25)"); await ef("__ef.fireFromShip()"); await steps(60); await look("o1"); await steps(260); await look("o2"); print(await info(), await ef('__ef.Deform.list.length'))
await steps(240); await look('o3')
# strike view: asteroid on Africa, seen from orbit; then fly there
await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=0.35; __ef.Destroy.orbit.pitch=0.1"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(8,22))"); await steps(330); await look("o4"); print(await info())
await ef("__ef.setMode('flight')"); await ef(G+"(14,22,260,3.14,0.75)"); await look('o5')
await ef(G+"(10.5,22,12,3.14,0.2)"); await look('o6')
await ef(G+"(9.0,22,20,3.14,0.12)"); await look("o7"); print(await info())
