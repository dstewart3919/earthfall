async def r(n):
    for i in range(3): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(60)
    await shot(n)
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')"); await ef("__ef.raise(5)"); await ef("__ef.look(__ef.WORLDS[5])"); await steps(20,1/30); await ef("__ef.settle()")
D="__ef.WORLDS[5].eye.clone().normalize()"; W="__ef.WORLDS[5].end.Weapons"; Z="new __ef.V3(0,0,1)"
await ef(f"{W}.antimatter({D}.applyAxisAngle({Z},-.35))&&0"); await ef(f"{W}.asteroid({D}.applyAxisAngle({Z},.4))&&0")
last=0
for n,t in [('g0',2.6),('g1',4),('g2',6),('g3',10),('g4',25),('g5',60)]: await steps(round((t-last)*30),1/30); last=t; await ef("__ef.settle()"); await r(n)
for i in range(70): await ef(f"window.LD={D}.applyAxisAngle({Z},{-.3+i*.008});{W}.laser(LD,1/30,null,'mega')&&0"); await steps(1,1/30)
await r('g6'); await ef(f"{W}.cracker({D})&&0"); await steps(170,1/30); await r('g7'); print(await ef("[__ef.WORLDS[5].state.integ,__ef.WORLDS[5].Gas.list.length]"))
await ef("__ef.setMode('flight')"); await ef("__ef.landfall(__ef.WORLDS[5])"); await steps(10,1/30); await ef("(()=>{const w=__ef.WORLDS[5],s=w.sun;__ef.place(12,Math.atan2(s.y,s.x)*57.3+40,900,w)})()"); await steps(5); await ef("__ef.settle()"); await r('g8'); await ef('__ef.WORLDS[5].Gas.clear()'); await steps(2); await r('ga'); print(await ef("__ef.Ship.alt"))
await ef("__ef.WORLDS[5].end.impactAt(__ef.WORLDS[5].eye.clone().normalize().applyAxisAngle(new __ef.V3(0,0,1),.05),500,.05,400)"); await steps(60,1/30); await ef("__ef.settle()"); await r('g9'); print(await ef("[__ef.Ship.alt,__ef.WORLDS[5].eye.length()]"))
