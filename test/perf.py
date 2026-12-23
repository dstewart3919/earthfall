"""Timings and pictures of the same scenes, to compare two versions."""
import asyncio
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
T="(()=>{const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);let b=1e9;for(let i=0;i<4;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);b=Math.min(b,performance.now()-t)}return Math.round(b)})()"
J="(()=>{let s=0,m=0;for(let i=0;i<40;i++){const t=performance.now();__ef.step(1/60);const d=performance.now()-t;s+=d;m=Math.max(m,d)}return (s/40).toFixed(2)+' ms, worst '+m.toFixed(1)})()"
TR="(()=>{const f=__ef.renderer.info;f.autoReset=false;f.reset();__ef.render();const n=f.render.triangles;f.autoReset=true;return n})()"
async def say(n): print(n.ljust(8),'frame',await ef(T),'| logic',await ef(J),'| triangles',await ef(TR)); await shot('v_'+n)
print(await ef('JSON.stringify(__ef.noiseInfo||0)'))
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("(()=>{let s=12345;Math.random=()=>((s=(s*16807)%2147483647)/2147483647)})()"); await ef('__ef.settle()')
await say('ground'); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.75; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()'); await say('orbit')
for a in ('(38,-100)','(5,-75)','(20,-120)'): await ef("__ef.fire('asteroid',"+D+a+")")
await steps(420); await ef('__ef.settle()'); await say('hits')
await ef("__ef.fire('cracker',"+D+"(30,-95))"); await steps(500); await ef('__ef.settle()'); await say('burning')
await ef("__ef.state.integ=0.0004"); await ef("__ef.fire('asteroid',"+D+"(20,-90))"); seen=False
for k in range(1500):
    await steps(1,1/30); await asyncio.sleep(.01)
    c=await ef('__ef.state.crack')
    if c>0.75 and not seen: seen=True; await say('cracks')
    if (await ef('__ef.state.phase'))=='gone': break
await steps(80); await say('burst'); await steps(800); await say('wreck')
