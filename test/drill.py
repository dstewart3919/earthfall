P="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
F="(function(x,y){const d="+P+"(x,y);if(d)__ef.fire('drill',d);return !!d})"
I="JSON.stringify({t:__ef.here().Deform.tunnels.map(c=>[c.core?'core':'through',Math.round(c.s1),c.mouths.length,c.mouths.map(m=>m.sea)]),i:__ef.here().state.integ})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.75; __ef.Destroy.orbit.pitch=0.5; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
print(await ef(F+"(0.62,0.12)")); await steps(45); await shot('d1'); await steps(35); await shot('d2'); await steps(40); await shot('d3'); await steps(120); await ef('__ef.settle()'); await steps(2)
await ef(F+"(0.08,0.02)"); await steps(110); await shot('d4'); await steps(200); await ef('__ef.settle()'); await steps(2); await shot('d5'); print(await ef(I))
await ef("__ef.Destroy.orbit.dist=6371*1.6"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('d6'); await ef("__ef.Destroy.orbit.dist=6371*2.9"); await steps(2)
await ef("__ef.Destroy.orbit.yaw+=Math.PI"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('d7'); await ef("__ef.Destroy.orbit.yaw-=Math.PI"); await steps(2)
