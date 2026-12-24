S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(20)
await ef(f"{S}.end.Weapons.throwjupiter({S}.eye.clone().normalize().applyAxisAngle(new __ef.V3(0,0,1),-.35))&&0"); await pg.wait_for_timeout(2500)
last=0
for n,t in [('h0',1.8),('h1',3.0),('h2',3.8),('h3',4.6),('h4',5.6),('h5',6.6),('h6',7.6),('h7',9.5),('h8',14)]: await steps(round((t-last)*30),1/30); last=t; await shot(n)
print(await ef(f"{S}.G")); await ef(f"{S}.end.rebuild()"); await steps(3); print(await ef(f"{S}.G"))
