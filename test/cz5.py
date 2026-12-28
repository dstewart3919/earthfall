# the comet's end: a crater, a shaft drilled through it, then broken up. There is no core
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
i=await ef("__ef.WORLDS.findIndex(w=>w.name=='comet')"); W=f"__ef.WORLDS[{i}]"; await ef(f"__ef.raise({i})"); await ef(f"(__ef.Ship.arrive({W}),1)"); await steps(5); await ef("__ef.setMode('strike')"); await steps(6); await ef("__ef.settle()")
D=f"{W}.eye.clone().normalize()"
await ef(f"{W}.end.Weapons.asteroid({D})&&0"); await steps(150,1/30); await ef("__ef.settle()"); await shot('cx0')
await ef(f"{W}.end.Weapons.drill({D})&&0"); await steps(200,1/30); await ef("__ef.settle()"); await shot('cx1')
await ef(f"({W}.state.integ=0.004,{W}.end.Weapons.asteroid({D})&&0)")
for k in range(200):
    await steps(6,1/30); await pg.wait_for_timeout(15)
    if k in (30,60): await shot('cx1b')
    if await ef(f"{W}.state.phase")=='gone': break
print('broke',k,await ef(f"{W}.state.phase")); last=0
for n,t in (('cx2',.6),('cx3',3),('cx4',8),('cx5',20),('cx6',40)):
    for q in range(int((t-last)*3)): await steps(10,1/30); await pg.wait_for_timeout(10)
    last=t; await shot(n); print(n,await ef(f"JSON.stringify([{W}.end.stats().pieces,{W}.end.stats().debris,{W}.end.stats().ends])"))
await ef(f"{W}.end.rebuild()"); await steps(20,1/30); await ef("__ef.settle()"); print(await ef(f"{W}.state.phase"))
