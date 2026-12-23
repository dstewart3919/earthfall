"""Frame time and picture with the cracks open, same seed: to compare two versions."""
import asyncio
T="(()=>{const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);let b=1e9;for(let i=0;i<3;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);b=Math.min(b,performance.now()-t)}return Math.round(b)})()"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.75; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.6"); await steps(4); await ef('__ef.settle()'); print('orbit frame',await ef(T),flush=True)
await ef("(()=>{let s=4242;Math.random=()=>((s=(s*16807)%2147483647)/2147483647)})()"); await ef("__ef.state.integ=0.0004"); await ef("__ef.Destroy.impactAt(new __ef.V3(-.13,-.78,.61).normalize(),300,1,100)")
for k in range(400):
    await steps(2,1/30); await asyncio.sleep(.03)
    if (await ef('__ef.state.crack'))>0.85: break
await steps(30,0); print('cracks frame',await ef(T),flush=True); await ef("__ef.state.shake=0"); await steps(1,0); await shot('q')
