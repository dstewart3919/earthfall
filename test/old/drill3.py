P="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
F="(function(x,y){const d="+P+"(x,y);if(d)__ef.fire('drill',d);return !!d})"
I="JSON.stringify({t:__ef.here().Deform.tunnels.map(c=>[c.core?'core':'through',Math.round(c.s1),c.mouths.length,c.mouths.map(m=>m.sea)]),i:__ef.here().state.integ})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.0; __ef.Destroy.orbit.dist=6371*2.9"); await steps(5); await ef('__ef.settle()')
await ef(F+"(0.02,0.36)"); await steps(62); await shot('d1'); await steps(300); await ef('__ef.settle()'); await steps(2); await shot('d2')
T="__ef.here().Deform.tunnels[0]"; print(await ef(I))
await ef("(function(){const q="+T+";window.go=k=>{const S=__ef.Ship;S.landed=false;S.speed=0;S.auto=null;S.pos.set(q.ox+q.x*k,q.oy+q.y*k,q.oz+q.z*k);__ef.face(new __ef.V3(q.ox+q.x*(k+4000),q.oy+q.y*(k+4000),q.oz+q.z*(k+4000)))};__ef.setMode('flight');go(-1500)})()"); await steps(1); await ef('__ef.settle()'); await steps(1); await shot('d3')
await ef("__ef.WORLDS[0].end.group.visible=false"); await shot('d4')
await ef("__ef.WORLDS[0].ground.group.children.forEach(m=>{if(m.isMesh)m.visible=false})"); await shot('d5')
await ef("__ef.WORLDS[0].end.group.visible=true"); await ef("go(3600)"); await steps(1); await ef('__ef.settle()'); await steps(1); await shot('d6')