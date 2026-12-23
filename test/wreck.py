"""The wreckage from the burst to the end: pieces eaten by the core, pieces turning to dust. Counts, timings and pictures."""
import asyncio
T="(()=>{const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);let b=1e9;for(let i=0;i<3;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);b=Math.min(b,performance.now()-t)}return Math.round(b)})()"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("(()=>{let s=4242;Math.random=()=>((s=(s*16807)%2147483647)/2147483647)})()"); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.75; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*3.6"); await steps(4); await ef('__ef.settle()')
await ef("__ef.state.integ=0.0004"); await ef("__ef.fire('asteroid',new __ef.V3(-.13,-.78,.61).normalize())"); seen=False
for k in range(1500):
    await steps(2,1/30); await asyncio.sleep(.02)
    if not seen and (await ef('__ef.state.crack'))>0.8: seen=True; print('cracks frame',await ef(T),flush=True); await shot('k0')
    if (await ef('__ef.state.phase'))=='gone': break
t=0
for i,s in enumerate((2,3,3,4,6,8,12,20)):
    for k in range(s*3): await steps(10,1/30); await asyncio.sleep(.03)
    await asyncio.sleep(.2); t+=s; print(t,'s pieces',await ef('JSON.stringify(__ef.Destroy.stats())'),'frame',await ef(T),flush=True); await shot('k%d'%(i+1))
