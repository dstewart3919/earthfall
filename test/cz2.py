# the comet: the slab from four sides, with and without its tail, and close to the ground
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
i=await ef("__ef.WORLDS.findIndex(w=>w.name=='comet')"); await ef(f"__ef.raise({i})"); await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}]),1)")
for k in range(5): await steps(4,1/30); await ef("__ef.settle()"); await pg.wait_for_timeout(400)
await shot('cy0'); await ef("__ef.setMode('strike')"); await steps(6)
for k,(y,p) in enumerate([(0,.3),(1.6,-.2),(3.1,.5),(4.7,.1)]):
    await ef(f"(()=>{{const o=__ef.here().end.orbit;o.yaw={y};o.pitch={p};o.dist=6371*7}})()"); await steps(3,1/60); await ef("__ef.settle()"); await steps(2,1/60); await shot(f'cy{k+1}')
await ef("__ef.here().end.orbit.dist=6371*36"); await steps(3,1/60); await shot('cy5'); await ef("window.__T=__ef.Comet.group.children[0]; __T.material.uniforms.uK=({get value(){return 0},set value(v){}})"); await steps(2,1/60); await shot('cy6')
await ef("__ef.setMode('flight')"); await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)")
for k in range(4): await steps(4,1/30); await ef("__ef.settle()")
await shot('cy7'); print(await ef("[__ef.Ship.alt,__ef.Ship.landed]"))
