exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def at(la,lo,alt,n,pitch=-0.5):
    await ef(f"__ef.place({la},{lo},{alt})"); await ef(f"__ef.Ship.q.multiply(new __ef.THREE.Quaternion().setFromAxisAngle(new __ef.V3(1,0,0),{pitch}));__ef.Ship.snapCamera()")
    for k in range(4): await steps(3,0.001); await ef("__ef.settle()"); await pg.wait_for_timeout(1500)
    await r(n); print(n, await ef("JSON.stringify(__ef.Sharp&&__ef.Sharp.info)"))
    await ef("__ef.state.sharp=false"); await steps(40,0.001); await r(n+'x'); await ef("__ef.state.sharp=true"); await steps(40,0.001)
await at(40.7,-74,300,'s0'); await at(36,-112,600,'s1'); await at(45.9,7,150,'s2'); await at(30,31,1500,'s3',-0.9)
await ef("__ef.setMode('strike')"); await steps(4); await view('close',35,15); await pg.wait_for_timeout(3000); await steps(30,0.001); await r('s4'); print(await ef("JSON.stringify(__ef.Sharp.info)")); await ef("__ef.state.sharp=false"); await steps(40,0.001); await r('s4x')
