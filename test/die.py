S="__ef.WORLDS[10]"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(20); await ef("__ef.Star.debug.end()")
last=0
for i,t in enumerate([3,8,13,18,24,30,34,36.8,38.5,39.8,41,42,42.7,43.4,44.2,45,45.6,46.5,49]):
    await steps(round((t-last)*30),1/30); last=t; await shot('d%02d'%i); print(t,await ef(f"[+{S}.G.toFixed(2),+(__ef.WORLDS[10].end.orbit.dist/6371/{S}.G).toFixed(2),{S}.state.phase]"))
