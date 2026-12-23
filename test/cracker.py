D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.7"); await steps(5)
await ef(W+".cracker("+D+"(36,-100))"); await steps(66,1/30); await shot('z1'); await steps(40,1/30); await shot('z2'); await steps(260,1/30); await ef('__ef.settle()'); await steps(2); await shot('z3')
await ef("__ef.Destroy.orbit.dist=6371*1.5"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('z4'); await ef("__ef.Destroy.orbit.dist=6371*2.7")
for i in range(2): await ef(W+".cracker("+D+"(36,-100))"); await steps(180,1/30)
await steps(150,1/30); await ef('__ef.settle()'); await steps(2); await shot('z5')
print('tunnels',await ef('__ef.Deform.tunnels.length'),'list',await ef('__ef.Deform.list.length'),'integ',await ef('__ef.state.integ'),'deepest',await ef("(function(){const o={cut:0,rim:0,burn:0,r:0},d="+D+"(36,-100);__ef.Deform.sample(d.x,d.y,d.z,o);return Math.round(o.cut)})()"))
print('sample us in cracks / clean',await ef("(function(){const o={cut:0,rim:0,burn:0,r:0},f=(a)=>{const d="+D+"(a,-100),t=performance.now();for(let i=0;i<40000;i++)__ef.Deform.sample(d.x+Math.sin(i)*0.1,d.y,d.z+Math.cos(i)*0.1,o);return ((performance.now()-t)/40).toFixed(2)};f(36);return f(36)+' / '+f(-60)})()"))
await ef(W+".cracker("+D+"(36,-100))"); 
while (await ef('__ef.state.phase'))!='gone': await steps(5,1/30)
await steps(60,1/30); await shot('z6')

print('after',await ef('__ef.state.phase'))
