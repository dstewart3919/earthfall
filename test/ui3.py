await steps(3); await ef('__ef.warm.then(()=>1)'); W="__ef.WORLDS[5]"
await ef(f"{W}.raise()"); await ef(f"__ef.landfall({W},null)"); await steps(3)
await ef(f"(()=>{{const w={W},u=w.outw(w.sun.clone().applyAxisAngle(new __ef.V3(0,0,1),.9)).normalize(),S=__ef.Ship;S.pos.copy(w.C).addScaledVector(u,w.R+2);S.throttle=0;S.speed=0;S.drift=0;S.snapCamera();}})()"); await steps(2); await ef("__ef.settle()"); await steps(2)
print('shown',await ef("!document.getElementById('bDive').hidden")); await shot('u0'); await ef("document.getElementById('bDive').click()")
for i in range(700):
    await steps(1,1/15)
    if await ef("__ef.Ship.alt<-60"): break
await shot('u1'); print(await ef("[document.getElementById('bDive').textContent,document.getElementById('far').textContent,document.getElementById('regime').textContent]"))
await ef("__ef.go('jump',__ef.WORLDS[7])"); 
for i in range(900):
    await steps(1,1/15)
    if i%30==0: await pg.wait_for_timeout(120)
    if await ef("__ef.Ship.at===__ef.WORLDS[7]&&!__ef.Jump.on"): break
print('jumped out of the deep',i/15,await ef("[__ef.Ship.at.name,__ef.Ship.under]"))
await ef(f"__ef.landfall({W},null)"); await steps(3); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({W})"); await steps(3); await shot('u2')
print('peel button', await ef("!document.querySelector('[data-w=peel]').hidden"))
await ef(f"{W}.end.impactAt({W}.eye.clone().normalize(),900,.1,500)"); await steps(215,1/30); await shot('u3')
await ef(f"{W}.end.rebuild();{W}.end.Weapons.deepfreeze({W}.eye.clone().normalize())"); await steps(330,1/30); await shot('u4'); await ef(f"{W}.end.Weapons.cracker({W}.eye.clone().normalize())"); 
for i in range(400):
    await steps(1,1/30); await pg.wait_for_timeout(15)
    if await ef(f"{W}.state.phase")=='gone': break
await steps(50,1/30); await shot('u5'); print(i, await ef(f"[{W}.state.phase]"))
await ef("__ef.look(__ef.WORLDS[0])"); await steps(2); print('peel on earth hidden', await ef("document.querySelector('[data-w=peel]').hidden"))
await ef("__ef.setMode('flight')"); print(await ef("(()=>{document.getElementById('bWorld').click();return [...document.querySelectorAll('.drow b')].map(b=>b.textContent).join(', ')})()")); await shot('u6')
