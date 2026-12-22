import json
await steps(3); await ef("__ef.setMode('strike')"); await steps(5)
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await ef("__ef.Destroy.orbit.yaw=-1.6; __ef.Destroy.orbit.pitch=0.5")
await ef("__ef.fire('meteor',"+D+"(40.9,-74.3))"); await ef("__ef.fire('cracker',"+D+"(30,-95))"); await steps(200); await ef('__ef.settle()'); await shot('e1')
await steps(170); await shot('e2'); await steps(80); await shot('e3'); await steps(200); await shot('e4'); print(await ef('JSON.stringify(__ef.info())'))
await pg.click('#bRebuild'); await steps(5); await ef('__ef.settle()'); await shot('e5'); print(await ef('JSON.stringify(__ef.info())'), await ef('__ef.Deform.list.length'))
await ef("__ef.setMode('flight')"); await steps(5); await ef('__ef.settle()'); await shot('e6')
