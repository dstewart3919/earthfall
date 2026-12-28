D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('flight'); __ef.place(36.0,-74.5,8); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(30,10,-10)))"); await steps(3)
await ef("__ef.WORLDS[0].Sea.hit("+D+"(33,-64),500,1)")
for i in range(3):
    await steps(80); await ef("__ef.place(36.0,-74.5,8); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(30,10,-10)))"); await steps(1); await ef('__ef.settle()'); await steps(1); await shot('s%d'%(i+7))
