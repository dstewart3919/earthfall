await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*3.2"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
t=0
for i,(name,to) in enumerate([('k1',2),('k2',6),('k3',14),('k4',26),('k5',40),('k6',62)]):
    while t<to: await steps(30,1/30); t+=1
    if i==2: await ef("__ef.Destroy.orbit.dist=6371*1.9")
    await shot(name)
print(await ef('JSON.stringify(__ef.info())'))
