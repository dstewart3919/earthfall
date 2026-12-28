await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*1.5"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
H="(function(on){__ef.Destroy.group.children.forEach(m=>{if(!(m.geometry&&m.geometry.type==='SphereGeometry')&&!m.isLight)m.visible=on})})"
T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<4;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/4)})()"
t=0
for name,to in [('n1',22),('n2',34),('n3',62)]:
    while t<to: await steps(30,1/30); t+=1
    await ef(H+"(false)"); await shot(name)
    if name=='n2': print('core alone, frame ms',await ef(T),await ef(T))
    if name=='n3':
        await ef("__ef.Destroy.orbit.yaw+=0.35"); await steps(1,1/60); await ef(H+"(false)"); await shot('n4'); await ef("__ef.Destroy.orbit.dist=6371*0.85"); await steps(1,1/60); await ef(H+"(false)"); await shot('n5'); print('cold core close, frame ms',await ef(T))
    await ef(H+"(true)")
