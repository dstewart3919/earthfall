import json
async def look(name):
    await ef('__ef.settle()'); await steps(1,0); await shot(name); print(name, await ef('JSON.stringify(__ef.info())'))
print('ground h', await ef('__ef.Earth.groundAt(__ef.WORLDS[0].home)'))
await steps(2); await look('b0')
await ef("__ef.auto('launch')")
t=0
for name,n in [('b1',240),('b2',600),('b3',600),('b4',900),('b5',1500)]:
    for k in range(n//60): await steps(60)
    await look(name)
