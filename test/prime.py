import json
# sitting still on the pad: the other worlds are built in the background, and how long that takes here. Then take off part way through a second load and see it stop
await pg.wait_for_timeout(3000); await ef("__ef.warm.then(()=>1)"); t0=await ef("performance.now()")
Q="JSON.stringify([[1,5,2,4,6,3].map(i=>[__ef.WORLDS[i].name,!!__ef.WORLDS[i].ground,!!__ef.WORLDS[i].warmed,!!__ef.WORLDS[i].kitted]),__ef.renderer.info.programs.length])"
done=None
for i in range(60):
    await pg.wait_for_timeout(5000); s=json.loads(await ef(Q))
    if i%4==0: print(i*5,'s', s[1], [x[0][:3]+('G' if x[1] else '-')+('W' if x[2] else '-')+('K' if x[3] else '-') for x in s[0]])
    if all(x[1] for x in s[0]) and await ef("Promise.race([Promise.all([5,2,4,6,3].map(i=>__ef.WORLDS[i].warmed)).then(()=>true),new Promise(f=>setTimeout(()=>f(false),50))])"): done=i*5; break
print('all built after about',done,'s of sitting still; programs',json.loads(await ef(Q))[1])
