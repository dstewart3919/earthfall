exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await strike(); await view('over',20,-100)
await fire('cracker',20,-100)
for i,t in enumerate([1.5,1.5,1.5,2,3,6]): await run(t); await r(f'c{i}')
await view('close',20,-100,'c6'); await view('rim',20,-100,'c7'); await view('side',20,-100,'c8')
await ef("__ef.setMode('flight')"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for i,(la,lo,alt) in enumerate([(20,-125,300),(20,-112,200),(20,-104,150),(20,-100,100)]):
    await ef(f"__ef.place({la},{lo},{alt})"); await ef(f"__ef.face(__ef.here().C.clone().add(__ef.here().outw({D}(20,-99)).multiplyScalar(6371+__ef.here().groundAt({D}(20,-99)))))"); await steps(4,0.001); await ef("__ef.settle()"); await steps(2,0.001); await ef("__ef.settle()"); await r(f'c{9+i}'); print(await ef("[__ef.Ship.alt,__ef.here().groundAt("+D+f"({la},{lo}))]"))
