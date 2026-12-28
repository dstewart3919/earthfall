import asyncio
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-2.5; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
for a in ('(18,-140)','(22,-128)'):
    await ef("__ef.fire('cracker',"+D+a+")"); await steps(260)
await shot('h1'); await steps(300); await shot('h2'); await steps(4); await shot('h3')
await ef("__ef.state.integ=0.0005"); await ef("__ef.Destroy.impactAt("+D+"(30,-120),200,1,100)"); await steps(200); await shot('h4')
for k in range(500):
    await steps(1,1/30); await asyncio.sleep(.03)
    if (await ef('__ef.state.phase'))=='gone': break
print('phase',await ef('__ef.state.phase'))
for j,n in enumerate((500,500,500)): await steps(n); await shot('h%d'%(j+5))
