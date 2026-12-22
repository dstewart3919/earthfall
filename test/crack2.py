D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*3"); await steps(5)
for i in range(4): await ef("__ef.fire('cracker',"+D+f"({20+i*8},{-40+i*25}))"); await steps(150)
await steps(120); await ef('__ef.settle()'); await shot('c1')
while (await ef('__ef.state.phase'))!='gone': await steps(5)
await steps(10); await shot('c2'); await steps(50); await shot('c3'); await steps(120); await shot('c4'); print(await ef('JSON.stringify(__ef.info())'))
