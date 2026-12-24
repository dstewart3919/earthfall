# the sun as a place: from the Earth, jump to it, look round, go down, float; fly away again
async def wait(cond,n=300,k=6):
    for q in range(n):
        await steps(k,1/30); await pg.wait_for_timeout(8)
        if await ef(cond): return q
    return -1
S="__ef.WORLDS[10]"
async def put(alt,look,name,lat=10,lon=52,t=25):
    await ef(f"(()=>{{const e=__ef,S=e.Ship,d=new e.V3(Math.cos({lat}/57.3)*Math.cos({lon}/57.3),Math.cos({lat}/57.3)*Math.sin({lon}/57.3),Math.sin({lat}/57.3)),c={S}.C;S.landed=false;S.auto=null;S.throttle=0;S.speed=0;S.pos.copy(c).addScaledVector(d,695700+{alt});S.at={S};const n=new e.V3(0,0,1).addScaledVector(d,-d.z).normalize();window.T=S.pos.clone().addScaledVector(n,Math.cos({look}/57.3)*1e4).addScaledVector(d,Math.sin({look}/57.3)*1e4);S.snapCamera();e.face(T)}})()"); await steps(1); await ef("__ef.face(T)"); await steps(t,1/30); await shot(name)
await steps(3); await ef("__ef.place(40.7,-74,300)"); await ef("__ef.face(__ef.sunPos)"); await steps(1); await ef("__ef.face(__ef.sunPos)"); await steps(12); await shot('sn0')
await ef(f"__ef.go('jump',{S})"); await steps(30); print('jumped',await wait("!__ef.Jump.on")); await shot('sn1'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.alt])"))
await put(9e5,-60,'sn2'); await put(1.6e5,-22,'sn3',-14,30); await put(5e4,-18,'sn4',-14,46); await put(1.2e4,-25,'sn5'); await put(3000,-14,'sn6'); await put(3000,-70,'sn7')
await put(4e4,-65,'sn8',-14,62); await ef("__ef.auto('return')"); print('floats',await wait("__ef.Ship.landed",300)); await shot('sn9'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.alt])"))
await put(1.1e5,-8,'t0',-14,50); await put(6e4,2,'t1',-31,60); await put(3e5,-28,'t2',5,86); await ef("__ef.Sun.erupt(__ef.Ship.pos.clone().sub(__ef.WORLDS[10].C).normalize().applyAxisAngle(new __ef.V3(0,0,1),0),1)"); await put(9e4,-60,'t3',-15,59,60)
await put(2500,-20,'t4',10,52); await ef("__ef.go('jump',__ef.WORLDS[0])"); print('home',await wait("!__ef.Jump.on&&!__ef.Jump.wait",300)); await steps(10); await shot('t5'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.alt])"))
await ef("__ef.place(40.7,-74,0.5)"); await steps(5); await ef("__ef.face(__ef.sunPos)"); await steps(3); await ef("__ef.face(__ef.sunPos)"); await steps(3); await shot('t6')
await ef("__ef.steer(__ef.WORLDS[10])&&0"); await steps(420,1/30); print(await ef("JSON.stringify([!!__ef.Comet.steering(),__ef.Ship.at.name])"))
