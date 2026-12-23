import asyncio
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*3.4"); await steps(5); await ef('__ef.settle()')
n=0
while (await ef('__ef.state.phase'))=='alive' and n<150: await ef("__ef.Destroy.impactAt("+D+"(38,-100),500,0.07,170)"); await steps(3); n+=1
print('asteroids on one spot',n,'burning',await ef('+__ef.WORLDS[0].Fire.burning.toFixed(2)'))
t=0
for k in range(700):
    await steps(1,1/30); await asyncio.sleep(.02); t+=1/30
    if k in (25,60,95,130,170,260): await shot('e%d'%k); print('t %.1f'%t,'burning',await ef('+__ef.WORLDS[0].Fire.burning.toFixed(2)'),'crack',await ef('+__ef.state.crack.toFixed(2)'))
    if (await ef('__ef.state.phase'))=='gone': break
print('burst at %.1f'%t)
for i,m in enumerate((150,2100)): await steps(m); print("embers",await ef("__ef.WORLDS[0].end.group.children.filter(c=>c.type==\"Points\").map(c=>c.geometry.drawRange.count).join()")); await shot('f%d'%(i+1))
print(await ef('JSON.stringify(__ef.Destroy.stats())'))
