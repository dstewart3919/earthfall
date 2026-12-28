D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*3.0"); await steps(5)
await ef(W+".star("+D+"(40,-110))"); await ef(W+".comet("+D+"(10,-120))"); await steps(300,1/30)
await ef("__ef.state.integ=0.0004"); await ef(W+".meteor("+D+"(-10,-60))")
while (await ef('__ef.state.phase'))=='alive': await steps(5,1/30)
J="(function(){const t=performance.now();__ef.step(1/30,1);return performance.now()-t})()" if False else None
await steps(150,1/30); await ef('__ef.settle()'); await steps(1,1/30); await shot('u1')
while (await ef('__ef.state.phase'))!='gone': await steps(1,1/30)
await steps(1,1/30); await shot('u2'); await steps(110,1/30); await shot('u3'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
await steps(200,1/30); await ef("__ef.Destroy.orbit.dist=6371*2.0"); await steps(2,1/30); await shot('u4'); await steps(400,1/30); await shot('u5'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
