D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.7"); await steps(5); await ef('__ef.settle()')
await ef("__ef.fire('asteroid',"+D+"(38,-102))")
for k in range(200):
    await steps(2)
    if await ef('__ef.Destroy.group&&__ef.WORLDS[0].Waves.list.length'): break
await steps(24); await shot('w1'); await steps(50); await shot('w2'); await steps(300); await ef('__ef.settle()'); await steps(1); await shot('w3'); await steps(900); await shot('w4'); print('burning',await ef('__ef.WORLDS[0].Fire.burning.toFixed(3)'))
await ef("__ef.fire('cracker',"+D+"(30,-95))"); await steps(126); await steps(40); await shot('w5'); await steps(110); await shot('w6'); await steps(420,1/30); await ef('__ef.settle()'); await steps(2); await shot('w7'); print('burning',await ef('__ef.WORLDS[0].Fire.burning.toFixed(3)')); await steps(1500,1/30); await ef('__ef.settle()'); await steps(2); await shot('w8'); print('later',await ef('__ef.WORLDS[0].Fire.burning.toFixed(3)'),await ef('__ef.WORLDS[0].Fire.fronts.length'))
