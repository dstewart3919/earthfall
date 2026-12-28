D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
G="(function(lat,lon,alt,brg,down){const E=__ef;E.place(lat,lon,alt);const up=E.Ship.pos.clone().normalize(),n=new E.V3(0,0,1),e=new E.V3().crossVectors(n,up).normalize(),no=new E.V3().crossVectors(up,e);const f=no.multiplyScalar(Math.cos(brg)).addScaledVector(e,Math.sin(brg));E.face(E.Ship.pos.clone().addScaledVector(f,10).addScaledVector(up,-down*10));})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.75; __ef.Destroy.orbit.pitch=0.6; __ef.Destroy.orbit.dist=6371*2.4"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(42,-100))"); await steps(160)
for i in range(4): await ef("__ef.fire('meteor',"+D+f"({36+i*2},{-88+i}))"); await steps(60)
await steps(240); await ef('__ef.settle()'); await shot('f1')
await ef("__ef.setMode('flight')"); await ef(G+"(47.5,-100,60,3.14,0.5)"); await steps(1,0); await ef('__ef.settle()'); await steps(2,0.02); await shot('f2')
await ef(G+"(46.2,-99,2.5,3.6,0.15)"); await steps(1,0); await ef('__ef.settle()'); await steps(2,0.02); await shot('f3')
await steps(600); await ef("__ef.setMode('strike')"); await steps(3); await ef('__ef.settle()'); await shot('f4'); print(await ef('JSON.stringify(__ef.info())'))
