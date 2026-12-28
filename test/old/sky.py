D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await shot('c0'); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5); await ef('__ef.settle()'); await steps(2); await shot('c1')
await steps(400,1/30); await shot('c2')
await ef(W+".comet("+D+"(5,-125))"); await steps(95,1/30); await shot('c3'); await steps(60,1/30); await shot('c4'); await steps(300,1/30); await shot('c5')
await ef(W+".antimatter("+D+"(10,-28))"); await steps(75,1/30); await shot('c6')
