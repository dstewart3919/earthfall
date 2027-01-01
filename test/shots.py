import json, os
# what firing the blasters does to the patches of ground: on plain land, and inside a very big crater
await steps(3); await ef("__ef.warm.then(()=>1)")
S="JSON.stringify(__ef.here().ground.stats)"
async def go(n,p=4):
    for k in range(n): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(p)
async def fire(name):
    a=json.loads(await ef(S)); B=[]
    await ef("(__ef.Blasters.Blaster.hold(true),1)")
    for j in range(12): await go(15); B.append(json.loads(await ef(S))['building'])
    await ef("(__ef.Blasters.Blaster.hold(false),1)"); b=json.loads(await ef(S)); w=0
    while json.loads(await ef(S))['building'] and w<400: await go(5); w+=5
    c=json.loads(await ef(S)); print('SHOT',name,'in 3 s of fire: made',b['fresh']-a['fresh'],'again',b['again']-a['again'],'thrown',b['thrown']-a['thrown'],'calls',b['calls']-a['calls'],'| waiting',B,'| all done after',w,'frames, total made',c['fresh']+c['again']-a['fresh']-a['again'])
await ef("(__ef.place(41.2,-75.4,0.5),__ef.Ship.landed=false,__ef.Ship.throttle=0,1)"); await steps(10); await ef("__ef.settle()"); await go(20)
await fire('land'); await shot('sh_land')
await ef("(__ef.fire('meteor'),1)"); await go(450); await ef("__ef.settle()"); await fire('crater'); await shot('sh_crater')
