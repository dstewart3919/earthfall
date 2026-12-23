D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('flight')"); await ef("__ef.place(36.15,-112.3,1.0)"); await ef("__ef.face("+D+"(36.25,-112.1).multiplyScalar(6372))"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('t1')
await ef("__ef.place(36,-140,0.6)"); await ef("__ef.face("+D+"(36.6,-139).multiplyScalar(6371))"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('t2')
await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.7"); await steps(5); await ef('__ef.settle()'); await steps(2); await shot('t3')
await ef(W+".asteroid("+D+"(22,-125))"); await ef(W+".asteroid("+D+"(38,-105))"); await ef(W+".comet("+D+"(-5,-110))"); await steps(150,1/30); await ef('__ef.settle()'); await steps(1); await shot('t4')
await steps(260,1/30); await ef('__ef.settle()'); await steps(2); await shot('t5'); await steps(700,1/30); await ef('__ef.settle()'); await steps(2); await shot('t6')
print(await ef("JSON.stringify(__ef.Deform.list.map(c=>[c.sea,Math.round(c.depth),c.lim===undefined?null:Math.round(c.lim)]))"))
