await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
import os
T=int(os.environ.get('W','5')); W=f"__ef.WORLDS[{T}]"
await ef(f"{W}.raise()"); await ef(f"__ef.landfall({W},null)"); await steps(3); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({W})"); await steps(3)
n=0
for l in range(5):
    await ef(f"{W}.end.Weapons.peel({W}.eye.clone().normalize().applyAxisAngle(new __ef.V3(0,0,1),.4))")
    for i in range(80):
        await steps(1,1/30)
        if await ef(f"{W}.peeled||0")>l: break
    if l==4: break
    if l==0:
        for q in (6,24,40,50): await steps(q,1/30); await shot(f'r{n}'); n+=1
        await steps(180,1/30)
    else:
        await steps(60,1/30); await shot(f'r{n}'); n+=1; await steps(240,1/30); await ef(f"{W}.end.orbit.dist=6371*3.4"); await steps(2,1/30); await shot(f'r{n}'); n+=1
    print(l,await ef(f"[{W}.peeled,{W}.R,{W}.state.integ,__ef.Ship.alt]"))
await steps(60,1/30); print(await ef(f"[{W}.state.phase]")); await ef(f"{W}.end.rebuild()"); await steps(5); await shot(f'r{n}'); print(n,await ef(f"[{W}.R,{W}.end.orbit.dist]"))
