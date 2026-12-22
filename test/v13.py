D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"; cam="new __ef.THREE.PerspectiveCamera()"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.6"); await steps(5)
await ef(W+".star("+D+"(48,-115))"); await ef(W+".comet("+D+"(8,-100))"); await ef(W+".barrage("+D+"(28,-90))")
for i in range(70): await ef(W+".laser("+D+f"({-12+i*0.1},{-140+i*0.8}),1/30,{cam},'powerful')"); await steps(1,1/30)
await ef(W+".laser(null)"); await steps(300,1/30); await ef('__ef.settle()'); await steps(3); await shot('x1')
await ef("__ef.Destroy.orbit.dist=6371*1.6"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('x2')
await ef("__ef.setMode('flight')"); await ef("__ef.place(30,-97,40)"); await ef("__ef.face("+D+"(28,-90).multiplyScalar(6300))"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('x3'); print(await ef('JSON.stringify(__ef.info())'))
await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*2.8")
for i in range(4): await ef(W+".cracker("+D+f"({20+i*8},{-110+i*15}))"); await steps(150)
while (await ef('__ef.state.phase'))=='alive': await ef(W+".antimatter("+D+"(0,-90))"); await steps(90)
while (await ef('__ef.state.phase'))!='gone': await steps(5)
await steps(200,1/30); await shot('x4'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
await ef("document.getElementById('bRebuild').click()"); await steps(20,1/30); await ef('__ef.settle()'); await steps(3); await shot('x5'); print(await ef('__ef.state.phase'),await ef('__ef.Deform.list.length'))
