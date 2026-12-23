D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-2.4; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.5"); await steps(5)
await ef("__ef.setMode('flight'); __ef.place(40.2,-73.2,1.5); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(30,6,-12)))"); await steps(3); await ef('__ef.settle()'); await steps(1); await shot('s1')
await ef("__ef.setMode('strike');__ef.Destroy.orbit.yaw=-2.4; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.5"); await steps(3)
await ef("__ef.fire('asteroid',"+D+"(28,-150))"); await steps(150)
G="""(function(){const m=__ef.WORLDS[0].Sea.map;if(!m)return 'no';const b=new Uint16Array(512*256*4);__ef.renderer.readRenderTargetPixels(m,0,0,512,256,b);const f=__ef.THREE.DataUtils.fromHalfFloat;let mx=-9,mn=9,s=0,fo=0,wa=0;for(let i=0;i<b.length;i+=4){const h=f(b[i]);mx=Math.max(mx,h);mn=Math.min(mn,h);s+=Math.abs(h);fo+=f(b[i+2]);wa=Math.max(wa,f(b[i+3]))}return [mx.toFixed(2),mn.toFixed(2),(s/131072).toFixed(4),(fo/131072).toFixed(4),wa.toFixed(2)].join(' ')})()"""
for i in range(5):
    await steps(100); print(await ef(G)); await ef('__ef.settle()'); await steps(1); await shot('s%d'%(i+2))
