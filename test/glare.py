await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.raise(1)"); await ef("__ef.landfall(__ef.WORLDS[1])"); await steps(5); await ef("__ef.Clock.t+=14.7"); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[1])"); await ef("(()=>{const w=__ef.WORLDS[1],d=w.toLocal(new __ef.V3(),new __ef.V3()).normalize(),o=w.end.orbit;o.yaw=Math.atan2(d.y,d.x)+.5;o.pitch=.15})()"); await steps(10); await ef("__ef.settle()"); await shot('j0')
await ef("__ef.state.integ=0.0001"); await ef("__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].home,300,1)"); await steps(200,1/30); await ef("__ef.settle()"); await shot('j1'); await ef("window.GU=__ef.WORLDS[1].ground.U"); print(await ef("[GU.uLpC.value[2].toArray(),GU.uLpP.value[2].toArray(),__ef.WORLDS[0].state.crack]"))
for i in range(60):
    await steps(10,1/30); await pg.wait_for_timeout(20)
    if await ef("__ef.state.phase")=='gone': break
await steps(8,1/30); print(await ef("__ef.state.phase")); await shot('j2')
await ef("__ef.setMode('flight')"); await steps(3); await ef("__ef.face(__ef.WORLDS[0].C)"); await steps(5,1/30); await shot('j3')
