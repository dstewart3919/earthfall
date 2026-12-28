D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5)
await ef(W+".wing("+D+"(35,-100))"); await steps(95,1/30); await shot('f1')
await steps(160,1/30); await ef(W+".dread("+D+"(10,-110))"); await steps(200,1/30); await shot('f2')
await steps(250,1/30); await ef(W+".barrage("+D+"(50,-105))"); await ef(W+".comet("+D+"(20,-85))"); await steps(260,1/30); await ef("__ef.Destroy.orbit.dist=6371*1.6"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('f3')
await steps(300,1/30); await ef("document.getElementById('bRebuild').click()"); await steps(20,1/30); await ef("__ef.Destroy.orbit.dist=6371*2.8"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('f4'); print(await ef('__ef.Deform.list.length'))
