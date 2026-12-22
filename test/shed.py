import time
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*3.4"); await steps(5)
t0=time.time(); await ef("__ef.Destroy.blowUp()"); await steps(10); print('burst s',round(time.time()-t0,1))
t=0
for name,to in [('s1',2),('s2',6),('s3',14),('s4',30),('s5',50)]:
    while t<to: await steps(30,1/30); t+=1
    if name=='s3': await ef("__ef.Destroy.orbit.dist=6371*2.2")
    await shot(name); print(name, await ef('JSON.stringify(__ef.Destroy.stats())'))
print(await ef('JSON.stringify(__ef.Destroy.stats())'))
