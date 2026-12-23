# Mars: from orbit, coming down, over the canyon, landed, looking at the sun low
await ef("__ef.look && 0"); M='__ef.WORLDS[2]'
print('sun over', await ef("(()=>{const d=__ef.sunPos.clone().normalize();return [Math.asin(d.z)*57.3,Math.atan2(d.y,d.x)*57.3]})()"))
await ef(f"__ef.place(0,-95,5200,{M});__ef.face({M}.C.clone())"); await steps(3); await ef('__ef.settle()'); await shot('m0')
await ef(f"__ef.place(-9,-80,60,{M})"); await ef(f"__ef.face({M}.C.clone().add(new __ef.V3(Math.cos(-.14)*Math.cos(-1.15),Math.cos(-.14)*Math.sin(-1.15),Math.sin(-.14)).multiplyScalar(3389)))"); await steps(4); await ef('__ef.settle()'); await shot('m1')
await ef(f"__ef.place(-9.6,-75,6,{M})"); await ef(f"__ef.face({M}.C.clone().add(new __ef.V3(Math.cos(-.17)*Math.cos(-1.2),Math.cos(-.17)*Math.sin(-1.2),Math.sin(-.17)).multiplyScalar(3389)))"); await steps(4); await ef('__ef.settle()'); await shot('m2')
await ef(f"__ef.place(18,-131,30,{M})"); await ef(f"__ef.face({M}.C.clone().add(new __ef.V3(Math.cos(.32)*Math.cos(-2.34),Math.cos(.32)*Math.sin(-2.34),Math.sin(.32)).multiplyScalar(3420)))"); await steps(4); await ef('__ef.settle()'); await shot('m3')
await ef(f"__ef.place(-6.6,-73.5,0.05,{M})"); await ef("__ef.face(__ef.Ship.pos.clone().add(__ef.sunPos.clone().sub(__ef.Ship.pos).normalize().multiplyScalar(50)).add(new __ef.V3(0,0,0)))"); await steps(4); await ef('__ef.settle()'); await shot('m4')
await ef(f"__ef.place(0,-30,0.3,{M})"); await steps(4); await ef('__ef.settle()'); await shot('m5'); print(await ef('__ef.Ship.regime()'))
