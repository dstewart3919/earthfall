import asyncio
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
for w,ns in (('star',(70,40)),('blackhole',(80,)),('heal',(100,60)),('antimatter',(60,)),('asteroid',(38,))):
    await ef("__ef.fire('%s',"%w+D+"(38,-100))")
    for j,n in enumerate(ns): await steps(n); await shot('w%s%d'%(w[0:2],j+1))
    await ef("__ef.Destroy.rebuild()"); await steps(4); await ef('__ef.settle()')
await ef("__ef.state.integ=0.0005"); await ef("__ef.Destroy.impactAt("+D+"(30,-90),200,1,100)")
for k in range(500):
    await steps(1,1/30); await asyncio.sleep(.03)
    if (await ef('__ef.state.phase'))=='gone': break
print('phase',await ef('__ef.state.phase'))
for j,n in enumerate((18,20,30,90,340)): await steps(n); await shot('c%d'%(j+1))
