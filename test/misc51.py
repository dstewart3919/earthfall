await steps(3); await pg.wait_for_timeout(2500); await ef("__ef.setMode('strike')"); await steps(3); vis="[...document.querySelectorAll('#wrow button')].filter(x=>!x.hidden).map(x=>x.textContent).join('|')"
print('earth',await ef(vis)); await ef("__ef.look(__ef.WORLDS[10])"); await steps(3); print('sun',await ef(vis))
J="__ef.WORLDS[5]"; await ef("__ef.raise(5)"); await ef(f"__ef.look({J})"); await steps(5,1/30); await ef("__ef.settle()")
await ef(f"{J}.end.Weapons.drill({J}.eye.clone().normalize().applyAxisAngle(new __ef.V3(0,0,1),.5))&&0"); await steps(150,1/30); print('drilled',await ef(f"[{J}.Deform.tunnels.length,{J}.Gas.list.length,{J}.state.integ]")); await shot('m1'); await steps(260,1/30); print('closed',await ef(f"[{J}.Deform.tunnels.length]")); await shot('m2')
await ef(f"{J}.end.Weapons.throwvenus({J}.eye.clone().normalize())&&0"); await steps(260,1/30); await shot('m3'); print(await ef(f"{J}.state.phase")); await ef(f"{J}.state.integ=.0001"); await ef(f"{J}.end.impactAt({J}.home,400,1)")
for i in range(80):
    await steps(10,1/30); await pg.wait_for_timeout(15)
    if await ef(f"{J}.state.phase")=='gone': break
await steps(20,1/30); await shot('m4'); print(await ef(f"{J}.state.phase")); await ef(f"{J}.end.rebuild()"); await steps(10); await ef("__ef.settle()"); await shot('m5')
# the blast from the sun reaching Jupiter while you watch, and the ring on the way
await ef("__ef.Star.debug.end()"); await steps(470,1/30); await ef(f"(()=>{{const w={J},o=w.end.orbit,s=w.sun;o.yaw=Math.atan2(s.y,s.x)+1.1;o.pitch=.2}})()")
for i in range(200):
    await steps(15,1/30)
    if await ef("__ef.Star.debug.t>46"): break
for i in range(60):
    await steps(6,1/30)
    if await ef(f"{J}.state.integ<.9"): break
print(await ef(f"[__ef.Star.debug.t,{J}.state.integ]")); await steps(20,1/30); await shot('m6'); await steps(60,1/30); await shot('m7')
