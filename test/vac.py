await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
W="__ef.WORLDS[0]"
await ef("__ef.setMode('strike')"); await steps(2); await ef(f"{W}.end.orbit.yaw+=.5")
async def run(s):
    for k in range(int(s*6)): await ef(f"{W}.state.atmoK=Math.min({W}.state.atmoK,.02)"); await steps(1,1/6)
await run(12); await shot('v0'); await run(8); await shot('v1'); await run(12); await shot('v2')
await ef("__ef.setMode('flight');__ef.place(25,-50,30);__ef.look&&0"); await run(1); await ef("__ef.settle()"); await steps(1,1/30); await shot('v3')
await ef("__ef.place(40.7,-73.0,.4)"); await run(1); await ef("__ef.settle()"); await steps(1,1/30); await shot('v4'); print(await ef(f"[{W}.Vacuum.p,__ef.Ship.alt]"))
await run(16); await ef("__ef.settle()"); await steps(1,1/30); await shot('v5'); await ef("__ef.setMode('strike')"); await steps(2); await shot('v6')
await ef(f"{W}.end.rebuild()"); await steps(20,1/10); await shot('v7')
M="__ef.WORLDS[1]"
print('moon', await ef(f"{M}.C.length()")); await ef(f"{W}.end.blowUp()"); 
for k in range(80): await steps(3,1/20); await pg.wait_for_timeout(15)
print(await ef(f"[{W}.state.phase,{M}.C.length()]")); await steps(600,1/10); print(await ef(f"{M}.C.length()")); await ef(f"{W}.end.rebuild()"); await steps(100,1/10); print('back',await ef(f"{M}.C.length()"))
d="(()=>__ef.WORLDS.slice(0,9).map(w=>Math.round(w.C.distanceTo(__ef.WORLDS[10].C)/1e5)/10).join())()"
print(await ef(d)); await ef("__ef.WORLDS[10].state.phase='gone'"); await steps(1200,1/10); print(await ef(d)); await ef("__ef.WORLDS[10].end.rebuild()"); await steps(200,1/10); print(await ef(d))
