T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<4;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/4)})()"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*3.2"); await ef("__ef.Destroy.blowUp()"); await steps(20)
while (await ef('__ef.state.phase'))!='gone': await steps(2)
await steps(120,1/30); r=[]
for i in range(4): await ef(T); r.append(await ef(T)); await steps(60,1/30)
print('wreck frame ms',r,await ef('JSON.stringify(__ef.Destroy.stats())'))
