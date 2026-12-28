D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.7"); await steps(5)
import asyncio
for i in range(4):
    await ef(W+".cracker("+D+"(%d,%d))"%(36+i*3,-100+i*5)); await steps(10,1/30); await asyncio.sleep(2); await steps(200 if i<3 else 58,1/30)
    if i<3: await ef('__ef.settle()'); await steps(2); await shot('l%d'%(i+1))
print('tunnels',await ef('__ef.Deform.tunnels.length'),'dents',await ef('__ef.Deform.list.length'),await ef('__ef.state.integ'),await ef('__ef.state.phase'))
await steps(100,1/30); await shot('l4')
for k in range(80):
    if (await ef('__ef.state.phase'))=='gone': break
    await steps(5,1/30); await asyncio.sleep(.3)
await steps(14,1/30); await shot('l5'); await steps(60,1/30); await shot('l6')
