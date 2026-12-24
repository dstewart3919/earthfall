S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef(f"__ef.face({S}.C)"); await steps(3); await ef("__ef.Star.debug.end()"); await steps(470,1/30); print(await ef(f"[{S}.state.phase,__ef.Star.debug.t]"))
last=await ef("__ef.Star.debug.t")
for n,t in [('i0',5),('i1',9),('i2',12.5),('i3',14.3),('i4',15)]: await steps(max(1,round((t-last)*30)),1/30); last=t; await ef(f"__ef.face({S}.C)"); await steps(1,.001); await shot(n)
await ef("__ef.setMode('strike')"); await steps(3); await shot('i5'); await steps(60,1/30); await shot('i6'); await steps(100,1/30); await shot('i7'); print(await ef("[__ef.state.integ,__ef.state.atmoK]")); await ef(f"{S}.end.rebuild()"); await steps(30,1/30); print(await ef("[__ef.state.integ,__ef.state.atmoK]"))
