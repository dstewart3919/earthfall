import os
# the ground at night: places low down and from space, whole and hit
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("(__ef.EARTH||1,1)")
O=os.environ.get('OUT','n')
for n,la,lo,al in (('a',35,100,0.6),('b',28.6,77.2,1.5),('c',28.6,77.2,40),('d',28.6,77.2,300),('e',28,85,3000)):
    await ef(f"(__ef.place({la},{lo},{al}),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"); await steps(20); await ef("__ef.settle()"); await steps(6); await shot(f'ni_{O}_{n}')
await ef("(__ef.place(28.9,77.6,0.8),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(10); await ef("__ef.settle()"); await ef("(__ef.Blasters.Blaster.hold(true),1)")
for k in range(16): await steps(10); await ef("(__ef.render(),1)"); await pg.wait_for_timeout(30)
await ef("(__ef.Blasters.Blaster.hold(false),1)")
for k in range(60): await steps(10); await pg.wait_for_timeout(10)
await ef("__ef.settle()"); await shot(f'ni_{O}_f')
await ef("(__ef.fire('meteor'),1)")
for k in range(40): await steps(20); await ef("(__ef.render(),1)"); await pg.wait_for_timeout(30)
await ef("__ef.settle()"); await shot(f'ni_{O}_g')
for k in range(120): await steps(20); await pg.wait_for_timeout(5)
await ef("__ef.settle()"); await shot(f'ni_{O}_h')
print('N',await ef("[__ef.Ship.alt,__ef.WORLDS[0].eye.clone().normalize().dot(__ef.WORLDS[0].sun)].join()"))
