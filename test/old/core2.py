await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*3.2"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
t=0
for i,(name,to) in enumerate([('j1',1),('j2',3),('j3',5),('j4',6),('j5',7),('j6',9)]):
    while t<to: await steps(30,1/30); t+=1
    await shot(name)
