# pictures: from the Earth, at the comet, on it, beside its tail, from strike view; the wrecks of thrown worlds
async def wait(cond,n=300,k=6):
    for q in range(n):
        await steps(k,1/30); await pg.wait_for_timeout(12)
        if await ef(cond): return q
    return -1
async def see(name): await pg.wait_for_timeout(300); await ef('__ef.settle()'); await steps(1,1/60); await shot(name)
C="__ef.WORLDS[9]"
await steps(3); await ef("__ef.place(40.7,-74,0.3)"); await ef(f"__ef.face({C}.C)"); await steps(1); await ef(f"__ef.face({C}.C)"); await see('e0')
await ef(f"__ef.place(40.7,-74,300)"); await ef(f"__ef.go('jump',{C})"); await steps(30); await wait("!__ef.Jump.on"); await see('e1')
await ef("__ef.Comet.debug.M=-0.10"); await steps(5); await see('e2'); await ef("__ef.auto('return')"); print('landed',await wait("__ef.Ship.landed",400)); await see('e3')
await ef(f"(()=>{{const S=__ef.Ship,c={C}.C,v=c.clone().sub(__ef.Comet.debug.SUN).normalize();const p=c.clone().addScaledVector(v,-2.6e6);p.x+=4e5;p.z+=9e5;S.landed=false;S.pos.copy(p);S.snapCamera();__ef.face(c.clone().addScaledVector(v,3e6))}})()"); await steps(2); await see('e4')
await ef(f"__ef.setMode('strike')"); await ef(f"__ef.look({C})"); await steps(10); await see('e5'); D=f"{C}.eye.clone().normalize()"
await ef(f"{C}.end.Weapons.asteroid({D})&&0"); await steps(110,1/30); await see('e6')
await ef(f"{C}.end.Weapons.throwmoon({D})&&0"); await steps(170,1/30); await see('e7'); await steps(300,1/30); await see('e8'); print(await ef(f"{C}.state.phase"))
await ef("__ef.look(__ef.WORLDS[1])"); await wait("__ef.WORLDS[1].awake",80); await steps(10); await ef("__ef.WORLDS[1].end.Weapons.throwmars(__ef.WORLDS[1].eye.clone().normalize())&&0"); await steps(190,1/30); await see('e9'); await steps(200,1/30); print(await ef("__ef.WORLDS[1].state.phase"))
