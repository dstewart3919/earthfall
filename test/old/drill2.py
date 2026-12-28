P="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
F="(function(x,y){const d="+P+"(x,y);if(d)__ef.fire('drill',d);return !!d})"
I="JSON.stringify({t:__ef.here().Deform.tunnels.map(c=>[c.core?'core':'through',Math.round(c.s1),c.mouths.length,c.mouths.map(m=>m.sea)]),i:__ef.here().state.integ})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.0; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
await ef(F+"(0.02,0.36)"); await steps(62); await shot('d1'); await steps(300); await ef('__ef.settle()'); await steps(2); await shot('d2')
T="__ef.here().Deform.tunnels[0]"; print(await ef(I))
await shot('d1'); await steps(200); await shot('d2')
await ef("__ef.setMode('strike');__ef.look(__ef.WORLDS[1]); __ef.WORLDS[1].end.orbit.dist=6371*2.8"); await steps(4); await ef('__ef.settle()'); await steps(1)
await ef(F+"(0.05,0.33)"); await steps(130); await ef(F+"(-0.1,0.0)"); await steps(260); await ef('__ef.settle()'); await steps(2); await shot('d3'); print('moon',await ef(I))
await ef("__ef.look(__ef.WORLDS[0]); __ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.0; __ef.Destroy.orbit.dist=6371*2.9"); await steps(2); await ef("__ef.fire('dome')") if await ef("!!__ef.Destroy.Weapons.dome") else print(await ef("Object.keys(__ef.Destroy.Weapons).join()"))
import asyncio
for i in range(10):
    await ef(F+"(%f,%f)"%([.3,-.35,.45,-.1,.1,-.5,.35,-.3,.2,.0][i],[.1,.1,-.2,-.3,.25,-.1,.33,.3,-.1,.4][i])); await steps(70,1/30); await asyncio.sleep(.3)
    if i==4: await shot('d4')
print(await ef(I),await ef('__ef.here().state.phase'))
for k in range(120):
    if (await ef('__ef.here().state.phase'))=='gone': break
    await steps(5,1/30); await asyncio.sleep(.3)
await steps(3,1/30); await shot('d5'); await steps(80,1/30); await shot('d6'); await ef("document.getElementById('bRebuild').click()"); await steps(5); print('rebuilt',await ef(I))