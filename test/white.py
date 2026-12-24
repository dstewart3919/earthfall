import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
W="__ef.WORLDS[1]"; await ef(f"{W}.raise()"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({W})"); await steps(3); await ef(f"{W}.end.orbit.dist=6371*3;{W}.end.orbit.yaw=.4"); await steps(3); await ef(f"{W}.state.integ=.0004"); await ef(f"{W}.end.impactAt({W}.eye.clone().normalize(),300,1)")
for k in range(700):
    await steps(2,1/30); await asyncio.sleep(.02)
    if await ef(f"{W}.state.phase")=='gone': break
await steps(3,1/30); await shot('w0'); print(await ef(f"JSON.stringify([{W}.ground.U?{W}.ground.U.uLpC.value.map(v=>[v.x,v.y,v.z]):0,{W}.ground.U.uLpP.value.map(v=>[v.x,v.y,v.z,v.w]),{W}.eye.toArray(),{W}.sun.toArray()])"))
await ef(f"{W}.ground.U.uLpC.value.forEach(v=>v.set(0,0,0))"); await ef("__ef.render()"); await shot('w1')
await steps(1,1/30); await ef(f"{W}.end.group.children.filter(c=>c.userData.P).forEach((c,i)=>c.visible=false)"); await ef("__ef.render()"); await shot('w2')
