import json
async def info(): return json.loads(await ef('JSON.stringify(__ef.info())'))
await ef("__ef.auto('launch')")
for k in range(60):
    await steps(60)
    i=await info()
    if not i['auto']: break
print('launch done after', (k+1), 's', i)
await steps(120); await ef('__ef.settle()'); await shot('t1')
await ef("__ef.auto('return')")
for k in range(160):
    await steps(60)
    i=await info()
    if k%10==0: print(k+1,'s alt %.2f spd %.3f'%(i['alt'],i['spd']), i['auto'], i['landed'])
    if k==12: await ef('__ef.settle()'); await shot('t2')
    if i['landed'] or not i['auto']: break
print('return ended after', k+1, 's', i, 'dist home km', await ef('__ef.Ship.pos.clone().normalize().angleTo(__ef.WORLDS[0].home)*6371'))
await steps(60); await ef('__ef.settle()'); await shot('t3'); print(await info())
# destroy mode
await ef("__ef.setMode('destroy')"); await steps(30); await ef('__ef.settle()'); await shot('d1')
await ef("__ef.fire('asteroid', new __ef.V3(-0.5,-0.7,0.5).normalize())"); await steps(150); await shot('d2'); print(await info())
await ef("__ef.fire('cracker')"); await steps(150); await shot('d3'); await steps(170); await shot('d4'); print(await info())
await steps(150); await shot('d5'); await steps(400); await shot('d6'); print(await info())
await ef("__ef.setMode('flight')"); await steps(30); await shot('d7')
await ef("__ef.Destroy.rebuild()"); await steps(5); await ef('__ef.settle()'); await shot('d8'); print(await info())
