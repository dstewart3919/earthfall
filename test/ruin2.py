import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); W="__ef.WORLDS[0]"; await ef("__ef.setMode('strike')"); await steps(3)
print('buttons earth',await ef("['burnsky','spinapart'].map(k=>document.querySelector('[data-w='+k+']').hidden)")); await ef("__ef.WORLDS[1].raise()"); await ef("__ef.look(__ef.WORLDS[1])"); await steps(3); print('moon',await ef("['burnsky','spinapart'].map(k=>document.querySelector('[data-w='+k+']').hidden)")); await ef("__ef.look(__ef.WORLDS[0])"); await steps(3)
await ef("document.querySelector('[data-w=spinapart]').click()"); await pg.mouse.move(195,420); await pg.mouse.down(); await pg.mouse.up(); await steps(90,1/30); print('spinning',await ef(f"[{W}.end.orbit.yaw,{W}.state.atmoK,__ef.Ship.landed]")); await steps(120,1/30); print('ship thrown',await ef("[__ef.Ship.landed,__ef.Ship.alt]"))
await ef(f"{W}.end.rebuild()"); await steps(10,1/30); print('rebuilt',await ef(f"[{W}.state.phase,{W}.state.atmoK,{W}.ground.U.uFlat.value]")); await shot('ra')
await ef("__ef.look(__ef.WORLDS[1])"); await steps(3); await ef("__ef.WORLDS[1].end.Weapons.spinapart(__ef.WORLDS[1].eye.clone().normalize())")
for k in range(230): await steps(3,1/30); await asyncio.sleep(.012)
await shot('rb'); print('moon',await ef("[__ef.WORLDS[1].state.phase]")); await ef("__ef.setMode('flight')"); await steps(10,1/30); await shot('rc')
