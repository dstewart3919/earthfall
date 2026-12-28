import asyncio
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.2; __ef.Destroy.orbit.dist=6371*2.7"); await steps(4); await ef('__ef.settle()')
await ef("__ef.state.integ=0.005"); await ef("__ef.fire('asteroid',new __ef.V3(-.6,-.5,.55).normalize())")
for k in range(200):
    if (await ef('__ef.state.phase'))!='alive': break
    await steps(5)
for k in range(100):
    if (await ef('__ef.state.phase'))=='gone' or (await ef('__ef.state.crack'))>.93: break
    await steps(4,1/30); await asyncio.sleep(.25)
print('crack',await ef('__ef.state.crack')); await shot('c1')
for k in range(100):
    if (await ef('__ef.state.phase'))=='gone': break
    await steps(1,1/30); await asyncio.sleep(.2)
await shot('c2'); await steps(10,1/30); await shot('c3'); print(await ef('JSON.stringify(__ef.Destroy.stats())')); await steps(45,1/30); await shot('c4'); await steps(150,1/30); await shot('c5'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
