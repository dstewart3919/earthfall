# the same views in two builds: OUT=name writes shots/ls_<name>_*.png and the numbers the crater dust reads
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),6000))")
O=os.environ.get('OUT','a')
await shot(f'ls_{O}_start')
for n,la,lo,al in (('ny',40.7,-74,1.2),('alps',46,8,6),('desert',24,20,2),('orbit',20,-60,3000),('sea',30,-50,.5)):
    await ef(f"(__ef.place({la},{lo},{al}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(20,1/60); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(40,1/60); await shot(f'ls_{O}_{n}')
print(await ef("JSON.stringify([[24,20],[46,8],[-15,-55]].map(([a,b])=>{const r=Math.PI/180,d=new __ef.V3(Math.cos(a*r)*Math.cos(b*r),Math.cos(a*r)*Math.sin(b*r),Math.sin(a*r));const l=__ef.EARTH?__ef.EARTH:__ef.WORLDS[0];return l.ground.landAt(d)}))"))
