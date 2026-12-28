await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*1.5"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
t=0
for name,to in [('m0',5),('m1',14),('m2',24),('m3',36),('m4',64)]:
    while t<to: await steps(30,1/30); t+=1
    await shot(name)


T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<4;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/4)})()"
print('frame ms with cold core',await ef(T),await ef(T))
