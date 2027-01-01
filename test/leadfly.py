import json, os
# fast and low: how much ground is not ready when it is wanted (patches late, summed over frames)
await steps(3); await ef("__ef.warm.then(()=>1)")
for at in ('41.2,-75.4,0.6','36,-112,2'):
    await ef(f"(__ef.place({at}),__ef.Ship.landed=false,__ef.Ship.throttle=1,__ef.Ship.boost=true,1)"); await ef("__ef.settle()")
    for k in range(130): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(4)
    a=json.loads(await ef("JSON.stringify(__ef.here().ground.stats)")); P=0
    for k in range(240): P+=await ef("(__ef.Ship.boost=true,__ef.step(1,1/60),__ef.render(),__ef.here().ground.stats.patches)"); await pg.wait_for_timeout(4)
    b=json.loads(await ef("JSON.stringify(__ef.here().ground.stats)")); print('LEAD',at,'late',b['late']-a['late'],'made',b['fresh']-a['fresh'],'ahead',b['ahead']-a['ahead'],'reused',b['reused']-a['reused'],'patches in view',P//240,await ef("[__ef.Ship.speed.toFixed(2),__ef.Ship.alt.toFixed(2)].join()"))
