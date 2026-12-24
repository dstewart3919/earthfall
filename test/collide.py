# throw Mars at the Earth, watch the ring become a moon; then Venus, which ends it
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*4.4"); await steps(4); await ef('__ef.settle()'); await ef("__ef.Destroy.Weapons.throwmoon&&0")
D="(()=>{const e=__ef.EARTH||__ef.WORLDS[0],v=__ef.eye.clone().normalize();return v.applyAxisAngle(new __ef.V3(0,0,1),-.45)})()"
await ef(f"__ef.Destroy.Weapons.throwmars({D})"); n=0
async def go(s,name):
    await steps(int(s*30),1/30); await pg.wait_for_timeout(250); await ef('__ef.settle()'); await shot(name)
await go(3.2,'x0'); await go(1.1,'x1'); await go(1.0,'x2'); await go(2.2,'x3'); await go(5,'x4'); await go(16,'x5'); await go(24,'x6'); print(await ef('JSON.stringify([__ef.state.phase,__ef.state.integ])'))
await ef(f"__ef.Destroy.Weapons.throwvenus({D})"); await go(5.0,'x7'); print(await ef('__ef.state.phase')); await go(17,'x8'); print(await ef('__ef.state.phase'))
await ef("document.getElementById('bRebuild').click()"); await steps(3); print(await ef('__ef.state.phase'))
