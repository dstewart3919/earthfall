import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.2; __ef.Destroy.orbit.dist=6371*2.7"); await steps(4); await ef('__ef.settle()'); await shot('h0')
await ef("""(function(){const g=__ef.renderer.getContext(),p=new Uint8Array(4);window.LOG=[];window.TICK=()=>{const n0=__ef.renderer.info.programs.length,a=performance.now();__ef.step(1,1/30);const b=performance.now();__ef.render();const c=performance.now();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);const d=performance.now();LOG.push([__ef.state.phase,+__ef.state.crack.toFixed(2),Math.round(b-a),Math.round(c-b),Math.round(d-c),__ef.renderer.info.programs.length-n0,__ef.renderer.info.programs.slice(n0).map(q=>q.cacheKey.length+':'+(q.name||q.type)).join()])}})()""")
await ef("__ef.state.integ=0.005"); await ef("__ef.fire('asteroid',new __ef.V3(-.6,-.5,.55).normalize())")
for k in range(900): # the run-up is not drawn, only the last of it
    if (await ef('__ef.state.crack'))>=0.985: break
    await steps(1,1/30); await asyncio.sleep(.03)
for k in range(60):
    await ef('TICK()'); await asyncio.sleep(.05)
    if (await ef('__ef.state.phase'))=='gone': break
for k in range(6): await ef('TICK()'); await asyncio.sleep(.05)
L=await ef('LOG'); g=[i for i,r in enumerate(L) if r[0]=='gone'][0]
print('phase crack | step ms, draw-call ms, gpu ms, new shaders'); prev=None
for i,r in enumerate(L):
    if r[5] or abs(i-g)<4 or r[2]>40 or r[0]!=prev: print(i-g,r)
    prev=r[0]
