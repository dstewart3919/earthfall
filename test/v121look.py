# cockpit, strike view with a big hit, and whether tiles are given back
import os
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500)
await ef("(__ef.place(40,-60,2),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(20); await ef("(document.getElementById('bView').click(),1)"); await steps(10); await ef("__ef.settle()")
for k in range(15): await ef("(__ef.render(),1)")
await shot('vl_0'); await ef("(document.getElementById('bView').click(),1)")
await ef("(document.getElementById('bMode')||document.querySelector('[id*=trike]')||[...document.querySelectorAll('button')].find(b=>/Strike/.test(b.textContent))).click()"); await steps(60,1/30)
for k in range(12): await ef("(__ef.render(),1)")
await shot('vl_1')
await ef("""(()=>{const W=__ef.WORLDS[0],d=__ef.camera.position.clone().sub(W.C).normalize();const c=W.Deform.add(W.inw?W.inw(d.clone()):d,700,300,W.state.t);W.ground.invalidate(W.inw?W.inw(d.clone()):d,c.a*4);return 1})()"""); await steps(40,1/30); await ef("__ef.settle()")
for k in range(12): await ef("(__ef.render(),1)")
await shot('vl_2')
print(await ef("JSON.stringify([__ef.LandCache.Tiles.free.length,__ef.renderer.info.memory.geometries])"))
for i in range(6):
    await ef(f"(__ef.place({10+i*12},{20+i*30},{[1,30,400,5,2000,0.5][i]}),1)"); await steps(6); await ef("__ef.settle()"); await ef("(__ef.render(),1)")
    print(await ef("JSON.stringify([__ef.LandCache.Tiles.free.length,__ef.renderer.info.memory.geometries])"))
