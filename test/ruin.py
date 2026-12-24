import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(i,w,nm,marks,pitch=.25,dist=3.6):
    W=f"__ef.WORLDS[{i}]"; await ef(f"{W}.raise()"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({W})"); await steps(3); await ef(f"{W}.end.orbit.dist=6371*{dist};{W}.end.orbit.pitch={pitch}"); await steps(3); await ef(f"{W}.end.Weapons.{w}({W}.eye.clone().normalize())"); t=0
    for m in marks:
        while t<m-1e-6: await steps(3,1/30); t+=.1; await asyncio.sleep(.012)
        await shot(f'{nm}{marks.index(m)}'); print(nm,m,await ef(f"[{W}.state.phase,+{W}.state.integ.toFixed(2),+{W}.state.atmoK.toFixed(2),+{W}.state.crack.toFixed(2),+{W}.end.orbit.yaw.toFixed(2),+(__ef.Ship.at.name=='earth')]"),flush=True)
await go(0,'burnsky','x',[3.2,5,6.5,8,11,18])
await ef("__ef.WORLDS[0].end.rebuild()"); await steps(10,1/30)
await go(5,'spinapart','y',[7,14,20])
