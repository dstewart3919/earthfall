import json
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.35; __ef.Destroy.orbit.pitch=0.45"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(30,-95))"); await steps(70); await ef('__ef.settle()'); await shot('t1')
for i in range(6): await ef("__ef.fire('asteroid',"+D+"(30,-95))"); await steps(150)
await steps(60); await ef('__ef.settle()'); await shot('t2'); print('tunnels', await ef('__ef.Deform.tunnels.length'), await ef('JSON.stringify(__ef.Deform.list.map(c=>[Math.round(c.r),Math.round(c.total),c.through]))'))
await ef("__ef.Destroy.orbit.dist=6371*1.9"); await steps(3); await ef('__ef.settle()'); await shot('t3')
await ef("__ef.setMode('flight'); __ef.Ship.pos.copy("+D+"(30,-95)).multiplyScalar(6371+500); __ef.Ship.landed=false; __ef.face(new __ef.V3(0,0,0))"); await steps(2); await ef('__ef.settle()'); await shot('t4')
await ef("__ef.Ship.pos.copy("+D+"(30,-95)).multiplyScalar(3000); __ef.face(new __ef.V3(0,0,0))"); await steps(2); await shot('t5'); print(await ef('JSON.stringify(__ef.info())'))
await ef("__ef.Ship.pos.copy("+D+"(30,-95)).multiplyScalar(6371+40).add(new __ef.V3(60,0,0)); __ef.face(new __ef.V3(0,0,0))"); await steps(2); await ef('__ef.settle()'); await shot('t6')
# laser from the other side of the world
await ef("__ef.setMode('strike'); __ef.Destroy.orbit.yaw=0.4; __ef.Destroy.orbit.pitch=0.2; __ef.Destroy.orbit.dist=6371*3.2"); await steps(3)
for i in range(60): await ef("__ef.Destroy.Weapons.laser("+D+"(10,25),0.25,__ef.camera)"); await steps(1,0.25)
await ef("__ef.Destroy.Weapons.laser(null)"); await steps(30); await ef('__ef.settle()'); await shot('t7'); print('tunnels', await ef('__ef.Deform.tunnels.length'), await ef('JSON.stringify(__ef.info())'))
await ef("__ef.setMode('flight'); __ef.Ship.pos.copy("+D+"(10,25)).multiplyScalar(6371+900); __ef.Ship.landed=false; __ef.face(new __ef.V3(0,0,0))"); await steps(2); await ef('__ef.settle()'); await shot('t8')
