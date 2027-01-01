import json
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("(__ef.place(41.2,-75.4,0.6),__ef.Ship.landed=false,__ef.Ship.throttle=1,__ef.Ship.boost=true,1)"); await ef("__ef.settle()")
p=0; o=[]
for k in range(300):
    s=json.loads(await ef("(__ef.Ship.boost=true,__ef.step(1,1/60),__ef.render(),JSON.stringify(__ef.here().ground.stats))")); await pg.wait_for_timeout(4); o.append((s['late']-p,s['building'],s['patches'])); p=s['late']
print('LL',o[::6])
