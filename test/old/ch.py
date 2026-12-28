import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); W="__ef.WORLDS[0]"; await ef("__ef.setMode('strike')"); await steps(3); await ef(f"{W}.end.Weapons.burnsky({W}.eye.clone().normalize())")
for i in range(9): await steps(45,1/30); print(await ef(f"(()=>{{const F={W}.Fire,a=x=>x.reduce((p,c)=>p+c,0)/x.length;return [a([...F.f]),a([...F.ch]),F.any,F.active,F.burning,F.order?F.order.length:0]}})()"))
