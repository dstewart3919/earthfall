await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*1.9"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
t=0
for name,to in [('m1',9),('m2',20),('m3',33),('m4',64)]:
    while t<to: await steps(30,1/30); t+=1
    await shot(name)
await ef("document.getElementById('bRebuild').click()"); await steps(20); await ef('__ef.settle()'); await shot('m5'); print(await ef('JSON.stringify(__ef.info())'))
