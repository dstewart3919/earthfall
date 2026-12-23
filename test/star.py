import asyncio
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.2; __ef.Destroy.orbit.dist=6371*2.7"); await steps(4); await ef('__ef.settle()')
await ef("__ef.state.integ=0.005"); await ef("__ef.fire('asteroid',new __ef.V3(-.6,-.5,.55).normalize())")
for k in range(200):
    if (await ef('__ef.state.phase'))!='alive': break
    await steps(5)
for k in range(100):
    if (await ef('__ef.state.phase'))=='gone' or (await ef('__ef.state.crack'))>.93: break
    await steps(4,1/30); await asyncio.sleep(.25)
await shot('c1')
print(await ef("JSON.stringify(__ef.Destroy.group.children.filter(m=>m.visible).map(m=>[m.type,m.geometry&&m.geometry.type,m.position.toArray().map(Math.round),m.scale.toArray().map(v=>+v.toFixed(2)),m.count]))"))
n=await ef("__ef.Destroy.group.children.length")
await ef("__ef.Destroy.group.visible=false"); await shot('c2'); await ef("__ef.Destroy.group.visible=true"); await ef("__ef.WORLDS[0].Lava.U.uLvN.value=0"); await shot('c3'); await steps(3,1/30); await shot('c4')
