D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.55; __ef.Destroy.orbit.dist=6371*1.9"); await steps(5)
await ef("__ef.fire('asteroid',"+D+"(38,-102))"); await steps(170)
for i,t in enumerate([90,240,500,1100]): await steps(t); await ef('__ef.settle()'); await steps(1); await shot('v%d'%(i+1))
R="""(function(){const L=__ef.WORLDS[0].Lava,w=L.wins[0];if(!w)return 'none';const r=__ef.renderer,n=w.S[0].width,b=new Float32Array(n*n*4);r.readRenderTargetPixels(w.S[w.cur],0,0,n,n,b);let v=0,so=0,mx=0,c=0;for(let i=0;i<b.length;i+=4){v+=b[i];so+=b[i+2];mx=Math.max(mx,b[i]);if(b[i]>.02)c++}return JSON.stringify({ready:w.ready,half:w.half,vol:Math.round(v),solid:Math.round(so),max:mx.toFixed(2),cells:c})})()"""
print(await ef(R))
await ef("__ef.Destroy.orbit.dist=6371*2.7"); await ef("__ef.fire('cracker',"+D+"(30,-95))"); await steps(10); import asyncio; await asyncio.sleep(2); await steps(400); await ef('__ef.settle()'); await steps(400); await ef('__ef.settle()'); await steps(1); await shot('v5'); print(await ef(R), await ef('__ef.WORLDS[0].Lava.wins.length'))
await ef("__ef.setMode('flight'); __ef.place(20,60,5); __ef.face(__ef.Ship.pos.clone().multiplyScalar(.99).add(new __ef.V3(-20,20,0)))"); await steps(2)
await ef("__ef.WORLDS[0].end.Weapons.asteroid(__ef.Ship.pos.clone().add(__ef.Ship.f.clone().multiplyScalar(9)).normalize(),__ef.Ship.pos.clone().add(__ef.Ship.u),1.6,0.004)"); await steps(170); await steps(300); await ef('__ef.settle()'); await steps(1); await shot('v6')
