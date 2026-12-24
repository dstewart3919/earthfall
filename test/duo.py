await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(20); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await shot('p0')
await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(2,1/30); await shot('p1')
last=0
for n,t in [('p2',3.0),('p3',5.2),('p4',9.0),('p5',10.9),('p6',11.7),('p7',12.7),('p8',13.9),('p9',14.9),('pa',16),('pb',18),('pc',22),('pd',30)]:
    await steps(round((t-last)*30)-0,1/30); last=t; await shot(n)
print(await ef("[__ef.WORLDS[10].state.phase,__ef.Star.debug.t]")); await ef("__ef.WORLDS[10].end.rebuild()"); await steps(60,1/30); await shot('pe')
