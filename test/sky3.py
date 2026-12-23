from PIL import Image, ImageChops
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5); await ef('__ef.settle()'); await steps(2); await shot('g1')
await steps(180,1/30); await shot('g2')
await ef(W+".blackhole("+D+"(5,-115))"); await steps(170,1/30); await shot('g3')
await ef("document.getElementById('bRebuild').click()"); await steps(60,1/30); await ef("__ef.Destroy.orbit.dist=6371*4.2"); await steps(3)
await ef(W+".comet("+D+"(15,-188))"); 
for i,n in enumerate([85,25,25]): await steps(n,1/30); await shot('g%d'%(i+4))
