P="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
F="(function(x,y){const d="+P+"(x,y);if(d)__ef.fire('drill',d);return !!d})"
I="JSON.stringify({t:__ef.here().Deform.tunnels.map(c=>[c.core?'core':'through',Math.round(c.s1),c.mouths.length,c.mouths.map(m=>m.sea)]),i:__ef.here().state.integ})"
import asyncio
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.0; __ef.Destroy.orbit.dist=6371*3.2"); await steps(4); await ef('__ef.settle()')
for i in range(10):
    await ef(F+"(%f,%f)"%([.3,-.35,.45,-.1,.1,-.5,.35,-.3,.2,.0][i],[.1,.1,-.2,-.3,.25,-.1,.3,.25,-.1,.33][i])); await steps(75,1/30); await asyncio.sleep(.2)
print(await ef('__ef.here().state.phase'))
await shot('d1')
for k in range(150):
    if (await ef('__ef.here().state.phase'))=='gone': break
    await steps(4,1/30); await asyncio.sleep(.3)
await shot('d2'); await steps(12,1/30); await shot('d3'); await steps(50,1/30); await shot('d4'); await ef("document.getElementById('bRebuild').click()"); await steps(5); print('rebuilt',await ef(I))