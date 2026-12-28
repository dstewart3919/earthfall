await ef('__ef.raise(1)')
await steps(3); print(await ef('JSON.stringify(__ef.info())')); await shot('m1')
await ef("__ef.setMode('strike')"); await steps(3); await ef("__ef.look(__ef.WORLDS[1]); __ef.WORLDS[1].end.orbit.dist=6371*2.6"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('m2')
await ef("__ef.WORLDS[1].end.orbit.dist=6371*1.35"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('m3')
await ef("__ef.setMode('flight'); __ef.place(0.67,174.47,6,__ef.WORLDS[1]); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(10,8,-1)).multiplyScalar(1))"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('m4'); print(await ef('JSON.stringify(__ef.info())'))
await ef("__ef.setMode('strike'); __ef.WORLDS[1].end.orbit.dist=6371*2.6"); await steps(3)
await ef("__ef.fire('asteroid',__ef.WORLDS[1].eye.clone().normalize())"); await steps(150); await ef('__ef.settle()'); await steps(2); await shot('m5'); print('moon',await ef('__ef.WORLDS[1].Deform.list.length'),'earth',await ef('__ef.WORLDS[0].Deform.list.length'),await ef('JSON.stringify(__ef.info())'))
import asyncio
for i in range(4): await ef("__ef.fire('cracker')"); await steps(10,1/30); await asyncio.sleep(1.5); await steps(130,1/30)
for k in range(90):
    if (await ef('__ef.here().state.phase'))=='gone': break
    await steps(5,1/30); await asyncio.sleep(.3)
await steps(70,1/30); await shot('m6'); print(await ef('JSON.stringify(__ef.WORLDS.map(w=>[w.name,w.state.phase,w.state.integ,w.end.stats().pieces]))'))
