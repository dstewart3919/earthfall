import os
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
O=os.environ.get('OUT','n')
await ef("(__ef.place(12,88,0.3),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(20)
for k in range(20): await ef("(__ef.step(6,1/60),__ef.render(),1)"); await pg.wait_for_timeout(50)
await ef("__ef.settle()"); await shot(f'nj_{O}_sea')
await ef("(__ef.place(27,80,2),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(10); await ef("(__ef.fire('meteor'),1)")
for k in range(500): await steps(20,1/30); 
await ef("(__ef.place(27.02,80.02,3),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(10); await ef("__ef.settle()"); await shot(f'nj_{O}_cold')
await ef("(__ef.place(27.3,80,60),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(10); await ef("__ef.settle()"); await shot(f'nj_{O}_cold60')
for w,la in ((2,1),(1,1)):
    await ef(f"(async()=>{{await __ef.raise({w});__ef.landfall(__ef.WORLDS[{w}],null);return 1}})()"); await steps(10)
    s=await ef(f"(()=>{{const W=__ef.WORLDS[{w}],s=W.sun;return [Math.asin(-s.z)*57.3*0.7+8,Math.atan2(-s.y,-s.x)*57.3+20]}})()")
    await ef(f"(__ef.place({s[0]},{s[1]},1.5,__ef.WORLDS[{w}]),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(10); await ef("__ef.settle()"); await steps(5); await shot(f'nj_{O}_w{w}')
