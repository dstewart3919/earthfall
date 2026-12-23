D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<6;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/6)})()"
await steps(5); await ef('__ef.settle()'); await ef(T); print('ground',await ef(T),await ef(T)); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*2.8"); await steps(5); await ef('__ef.settle()'); await ef(T); print('orbit',await ef(T))
for i in range(8): await ef("__ef.fire('asteroid',"+D+f"({10+i*6},{-130+i*9}))")
await steps(130,1/30); await ef(T); print('8 hits',await ef(T))
V='__ef.WORLDS[0].'
await ef(V+'ground.U.uLvN.value=0'); print('no lava',await ef(T)); await ef(V+'ground.U.uSeaOn.value=0'); print('no lava or sea',await ef(T))
await ef("__ef.WORLDS[0].end.group.visible=false"); print('no effects',await ef(T)); await ef('__ef.WORLDS[1].ground.group.visible=false'); print('no moon',await ef(T))
await ef(V+'ground.U.uLvN.value=2'); await ef(T)
SIM="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4),w=__ef.WORLDS[0];const go=()=>g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);go();let t=performance.now();for(let i=0;i<10;i++)w.Lava.update(1/60,__ef.renderer);go();const a=(performance.now()-t)/10;t=performance.now();for(let i=0;i<10;i++)w.Sea.update(1/60,__ef.renderer);go();return [a.toFixed(1),((performance.now()-t)/10).toFixed(1)].join(' lava ms / sea ms ')})()"
print('sim per frame',await ef(SIM))
