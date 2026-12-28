D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.6"); await steps(5)
await ef(W+".warhead("+D+"(45,-110))"); await ef(W+".cluster("+D+"(30,-85))"); await ef(W+".barrage("+D+"(20,-100))"); await ef(W+".storm("+D+"(55,-95))")
await steps(200,1/30); await shot('w1')
# drag a laser across: a trench
for i in range(60):
    await ef("__ef.Destroy.Weapons.laser("+D+f"({38+i*0.12},{-122+i*0.75}),1/30,__ef.camera,`laser`)"); await steps(1,1/30)
await ef("__ef.Destroy.Weapons.laser(null)")
await ef(W+".blackhole("+D+"(12,-80))"); await ef(W+".comet("+D+"(62,-125))")
await steps(330,1/30); await ef('__ef.settle()'); await steps(2); await shot('w2')
await steps(500,1/30); await ef('__ef.settle()'); await steps(2); await shot('w3'); print(await ef('JSON.stringify(__ef.info())'), await ef('__ef.Deform.list.length'))
await ef(W+".heal("+D+"(40,-105))"); await steps(360,1/30); await ef('__ef.settle()'); await steps(2); await shot('w4'); print(await ef('__ef.Deform.list.length'))
await ef(W+".moon("+D+"(25,-100))"); await steps(260,1/30); await ef('__ef.settle()'); await steps(2); await shot('w5'); print(await ef('JSON.stringify(__ef.info())'))
