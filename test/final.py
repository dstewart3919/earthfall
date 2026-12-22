import json
async def info(): return json.loads(await ef('JSON.stringify(__ef.info())'))
await steps(5); await ef('__ef.settle()'); await shot('f0')
await ef("__ef.Ship.throttle=1"); await steps(300); i=await info(); print('manual takeoff', round(i['alt'],3), round(i['spd'],3), i['landed'])
await ef("__ef.auto('launch')")
for k in range(60):
    await steps(60); i=await info()
    if k==8: await ef('__ef.settle()'); await shot('f1')
    if not i['auto']: break
print('orbit', k+1, 's', round(i['alt']))
await ef("__ef.face(new __ef.V3(0,0,0))"); await steps(2); await ef('__ef.settle()'); await shot('f2')
await ef("__ef.setMode('destroy')"); await steps(20)
await ef("__ef.fire('asteroid')"); await steps(170); await shot('f3')
await ef("__ef.fire('cracker')"); await steps(330); await shot('f4'); await steps(120); await shot('f5'); await steps(240); await shot('f6'); print(await info())
await ef("__ef.setMode('flight')"); await steps(60); await shot('f7'); print(await info())
await ef("__ef.Destroy.rebuild(); __ef.auto('return')")
for k in range(200):
    await steps(60); i=await info()
    if i['landed']: break
print('landed', i['landed'], 'after', k+1, 's')
