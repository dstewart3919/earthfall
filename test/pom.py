D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.6; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*1.35"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(36,-98))"); await steps(40,1/30); await shot('p0'); await steps(500,1/30); await ef('__ef.settle()'); await steps(3); await shot('p1')
await ef("__ef.Destroy.orbit.dist=6371*3.0"); await ef("__ef.Destroy.blowUp()"); await steps(10)
await steps(60,1/30); await shot('p2')
await steps(260,1/30); await ef("__ef.Destroy.orbit.dist=6371*1.7"); await steps(4,1/30); await shot('p3')
await steps(900,1/30); await ef("__ef.Destroy.orbit.dist=6371*1.25"); await steps(4,1/30); await shot('p4')
