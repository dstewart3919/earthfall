D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
cam="new __ef.THREE.PerspectiveCamera()"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5)
async def n(): return await ef('__ef.Deform.list.length'), round(await ef('__ef.state.integ'),3)
await ef(W+".star("+D+"(48,-120))"); await steps(125,1/30); await shot('a1'); print('star',await n())
await steps(120,1/30); await ef(W+".wing("+D+"(28,-95))"); await steps(105,1/30); await shot('a2'); await steps(140,1/30); print('wing',await n())
await ef(W+".dread("+D+"(8,-120))"); await ef(W+".ion("+D+"(35,-75))"); await ef(W+".plasma("+D+"(-5,-85))"); await steps(150,1/30); await shot('a3'); await steps(300,1/30); print('dread ion plasma',await n())
for k in ['powerful','mega','cryo','arc']:
    for i in range(12): await ef(W+".laser("+D+f"({-20},{-130+i*3}),1/30,{cam},'{k}')"); await steps(1,1/30)
await ef(W+".laser(null)"); print('beams',await n())
await ef('__ef.settle()'); await steps(2); await shot('a4')
b=await n(); await ef(W+".shield()"); await steps(20,1/30); await ef(W+".asteroid("+D+"(25,-105))"); await ef(W+".warhead("+D+"(10,-100))"); await steps(90,1/30); await shot('a5'); print('shield before/after',b,await n())
await steps(700,1/30); await ef(W+".dome("+D+"(20,-100))"); await steps(30,1/30); await shot('a6')
for i in range(130): await ef(W+".laser("+D+f"(-35,-100),1/10,{cam},'mega')"); await steps(1,1/30)
await ef(W+".laser(null)"); print('tunnels',await ef('__ef.Deform.tunnels.length'))
