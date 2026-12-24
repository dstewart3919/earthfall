# every world: how long it takes to make, and how it looks on arrival and close by
import json
await steps(3); await shot('p0')
for i in range(1,9):
    ms=await ef(f"(async()=>{{const t=performance.now();await __ef.raise({i});return Math.round(performance.now()-t)}})()")
    await ef(f"__ef.Ship.arrive(__ef.WORLDS[{i}])"); await steps(3); await ef('__ef.settle()'); await steps(1); await shot('p%d'%i); print(i,await ef(f"__ef.WORLDS[{i}].name"),ms,'ms',await ef('__ef.Ship.regime()'))
