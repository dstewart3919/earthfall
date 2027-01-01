await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("(__ef.place(41.2,-75.4,0.5),__ef.Ship.landed=false,__ef.Ship.throttle=0,1)"); await steps(10); await ef("__ef.settle()")
await ef("(__ef.fire('meteor'),1)")
for k in range(500): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(4); 
await shot('w0')
await ef("(__ef.Blasters.Blaster.hold(true),1)")
for j in range(5):
    for k in range(30): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(4)
    await shot('w%d'%(j+1)); print('W',await ef("JSON.stringify([__ef.here().ground.stats,__ef.here().Surf&&__ef.here().Surf.near])"))
await ef("(__ef.Blasters.Blaster.hold(false),1)")
for k in range(150): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(4)
await shot('w6')
