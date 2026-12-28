D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.2; __ef.Destroy.orbit.pitch=0.35; __ef.Destroy.orbit.dist=6371*3"); await steps(5)
await ef("__ef.fire('cracker',"+D+"(25,-80))"); await steps(160); print('after 1 cracker', await ef('__ef.state.integ'))
n=1
while (await ef('__ef.state.phase'))=='alive' and n<8 and False:
    await ef("__ef.fire('cracker',"+D+"(25,-80))"); await steps(150); n+=1
print('crackers needed', n, await ef('JSON.stringify(__ef.info())'))
await steps(60); await ef('__ef.settle()'); await shot('c1'); await steps(110); await shot('c2')
while (await ef('__ef.state.phase'))!='gone': await steps(5)
await steps(14); await shot('c3'); await steps(60); await shot('c4'); await steps(200); await shot('c5')
