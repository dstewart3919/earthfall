D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await shot('d0'); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5); await ef('__ef.settle()'); await steps(2); await shot('d1')
await steps(400,1/30); await shot('d2')
await ef("__ef.Destroy.orbit.dist=6371*4.4"); await ef(W+".comet("+D+"(12,-20))"); await ef(W+".asteroid("+D+"(30,-110))"); await steps(92,1/30); await shot('d3'); await steps(50,1/30); await shot('d4')
await ef("__ef.Destroy.orbit.dist=6371*2.6"); await ef(W+".blackhole("+D+"(0,-115))"); await steps(150,1/30); await shot('d5')
await ef("__ef.setMode('flight')"); await ef("__ef.place(33,-100,60)"); await ef("__ef.face("+D+"(5,-100).multiplyScalar(6500))"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('d6')
