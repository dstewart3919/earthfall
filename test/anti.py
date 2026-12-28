await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.setMode('strike')"); W="__ef.WORLDS[0]"
await steps(3); await ef(f"{W}.end.impactAt({W}.eye.clone().normalize(),1000,.1,600)")
for i,n in enumerate((40,60,60,45,20,30,60,120)):
    await steps(n,1/30); await pg.wait_for_timeout(700); await shot(f'a{i}')
print(await ef(f"[{W}.state.integ,{W}.end.orbit.yaw,{W}.state.phase]"))
await ef(f"{W}.end.rebuild();{W}.end.Weapons.deepfreeze({W}.eye.clone().normalize())")
for i,n in enumerate((100,120,120)): await steps(n,1/30); await pg.wait_for_timeout(500); await shot(f'f{i}')
await ef(f"{W}.end.impactAt({W}.eye.clone().normalize().applyAxisAngle(new __ef.V3(0,0,1),.35),200,.07)"); 
for i in range(200):
    await steps(1,1/30); await pg.wait_for_timeout(40)
    if i==14: await shot('f3')
    if await ef(f"{W}.state.crack")>.6: break
await shot('f4')
for i in range(300):
    await steps(1,1/30); await pg.wait_for_timeout(20)
    if await ef(f"{W}.state.phase")=='gone': break
for i,n in enumerate((15,60,200)): 
    for k in range(n//5): await steps(5,1/30); await pg.wait_for_timeout(10)
    await shot(f'f{5+i}')
print(i,await ef(f"{W}.end.stats()"))
