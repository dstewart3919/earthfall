import asyncio
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
PU="__ef.WORLDS[0].Waves.pulses.map(p=>[+p.k.toFixed(2),+p.t.toFixed(2)]).join(' | ')"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.7"); await steps(5); await ef('__ef.settle()')
for name,shots in (('asteroid',(8,14)),('cracker',(8,18,24))):
    await ef("__ef.fire('%s',"%name+D+"(34,-100))")
    for k in range(300):
        await steps(1)
        if await ef('__ef.WORLDS[0].Waves.pulses.length'): break
    print(name,await ef(PU))
    for j,n in enumerate(shots): await steps(n); await shot('p%s%d'%(name[0],j+1))
    await steps(200)
await ef("__ef.state.integ=0.004"); await ef("__ef.fire('meteor',"+D+"(34,-100))"); await ef("__ef.Destroy.impactAt("+D+"(30,-90),200,1,100)")
for k in range(500):
    await steps(1,1/30); await asyncio.sleep(.03)
    if (await ef('__ef.state.phase'))=='gone': break
print('end',await ef(PU))
for j,n in enumerate((8,14,18,20)): await steps(n); await shot('pe%d'%(j+1))
