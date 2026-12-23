D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<6;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/6)})()"
await steps(5); await ef('__ef.settle()'); await ef(T); print('ground',await ef(T),await ef(T)); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*2.8"); await steps(5); await ef('__ef.settle()'); await ef(T); print('orbit',await ef(T))
for i in range(8): await ef("__ef.fire('asteroid',"+D+f"({10+i*6},{-130+i*9}))")
await steps(130,1/30); print('8 hits',await ef(T)); await ef("document.getElementById('bRebuild').click()"); await steps(100,1/30); print('after rebuild craters',await ef('__ef.Deform.list.length'),await ef('__ef.state.integ'))
