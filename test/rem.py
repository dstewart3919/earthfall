await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(4); await ef("__ef.Star.debug.end()"); await steps(158,1/10)
for i,n in enumerate([10,25,40,80,120]):
    await steps(n,1/10); await shot('r%d'%i); print(await ef("__ef.Star.debug.t"))
