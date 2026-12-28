import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await steps(4); await ef('__ef.settle()')
for w,name in ((0,'x'),(1,'y')):
    await ef("__ef.look(__ef.WORLDS[%d])"%w); await ef("__ef.WORLDS[%d].end.orbit.dist=6371*4.2"%w); await steps(4); await ef('__ef.settle()')
    await ef("__ef.WORLDS[%d].state.integ=0.0004"%w); await ef("__ef.fire('asteroid')")
    for k in range(900):
        await steps(1,1/30); await asyncio.sleep(.015)
        if k==210: await shot(name+'0')
        if (await ef('__ef.WORLDS[%d].state.phase'%w))=='gone': break
    print(w,await ef('__ef.WORLDS[%d].state.phase'%w),k)
    for i,m in enumerate((240,840,1500)): await steps(m); await shot(name+str(i+1))
