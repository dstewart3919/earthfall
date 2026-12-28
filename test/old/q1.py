exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await strike(); await view('over',20,-100)
await fire('asteroid',20,-100); await run(6); await view('over',20,-100,'q0'); await view('side',20,-100,'q1')
await view('over',20,-100); await steps(2); print(await slice_(20,-100)); await run(1.5); await r('q2'); await run(2.5); await r('q3'); await run(4); await r('q4'); await view('side',20,-100,'q5'); await view('rim',20,-100,'q6')
await view('over',20,-100)
for i in range(400):
    await steps(1,1/30)
    if await ef("__ef.state.phase")!='cut': break
await run(1); await r('q7'); await run(6); await view('over',20,-100,'q8'); await view('side',20,-100,'q9'); await view('close',20,-100,'q10'); await view('rim',20,-100,'q11'); await view('far',20,-100,'q12'); print(await st())
