D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.6"); await steps(5)
for la,lo in [(38,-100),(38,-100),(30,-88),(45,-112)]: await ef("__ef.fire('asteroid',"+D+f"({la},{lo}))"); await steps(40)
await steps(120); await shot('r1'); await steps(600); await ef('__ef.settle()'); await steps(3); await shot('r2')
await ef("__ef.Destroy.orbit.dist=6371*1.45"); await steps(20); await ef('__ef.settle()'); await steps(3); await shot('r3'); print(await ef('JSON.stringify(__ef.info())'))
