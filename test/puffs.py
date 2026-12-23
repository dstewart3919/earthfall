D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await ef('__ef.warm.then(()=>1)'); await steps(3)
await ef("__ef.fire('meteor')")
for k in range(400):
    await steps(1)
    if await ef('__ef.Deform.list.length'): break
print('meteor landed after',k); await steps(8); await shot('g1'); await steps(40); await shot('g2'); await steps(80); await shot('g3')
await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
for w,ns in (('star',(165,60)),('antimatter',(100,30)),('heal',(200,)),('asteroid',(136,16,34))):
    await ef("__ef.fire('%s',"%w+D+"(38,-100))")
    for j,n in enumerate(ns): await steps(n); await shot('w%s%d'%(w[0:2],j+1))
    await ef("__ef.Destroy.rebuild()"); await steps(4); await ef('__ef.settle()')
