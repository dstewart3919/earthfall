T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<6;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/6)})()"
import asyncio
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.2; __ef.Destroy.orbit.dist=6371*2.7"); await steps(4); await ef('__ef.settle()')
await ef("__ef.state.integ=0.005"); await ef("__ef.fire('asteroid',new __ef.V3(-.6,-.5,.55).normalize())")
for k in range(200):
    if (await ef('__ef.state.phase'))!='alive': break
    await steps(5)
for k in range(100):
    if (await ef('__ef.state.phase'))=='gone' or (await ef('__ef.state.crack'))>.93: break
    await steps(4,1/30); await asyncio.sleep(.25)
await ef(T); print('cracking',await ef(T))
await ef('__ef.WORLDS[0].ground.U.uCrack.value=0'); print('same, cracks off',await ef(T))
