D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.0; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.5"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(33,-55))"); await steps(170); await ef('__ef.settle()'); await shot('s1')
for i,t in enumerate([170,300,420]): await steps(t); await ef('__ef.settle()'); await steps(1); await shot('s%d'%(i+2))
await ef("__ef.Destroy.orbit.dist=6371*1.45"); await steps(3); await ef('__ef.settle()'); await steps(1); await shot('s5')
await ef("__ef.setMode('flight'); __ef.Destroy.rebuild(); __ef.place(40.2,-73.2,1.5); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(30,6,-12)))"); await steps(3)
await ef("__ef.WORLDS[0].Sea.hit("+D+"(39.5,-66),300,1)")
for k in range(5): await steps(25)
await ef('__ef.settle()'); await steps(1); await shot('s6')
