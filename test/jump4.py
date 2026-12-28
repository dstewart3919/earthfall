import os
await steps(3); await ef('__ef.warm.then(()=>1)')
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def upto(p,t,n=None):
    for k in range(400):
        await steps(1,1/30)
        if await ef(f"__ef.Jump.phase=='{p}'&&__ef.Jump.t>={t}"): break
        if k%30==29: await pg.wait_for_timeout(300)
    if n: await shot(n)
T=int(os.environ.get('TO','1')); W=os.environ.get('WAY'); await ef(f"__ef.WORLDS[{T}].raise()")
if W: await ef(f"__ef.Ship.came[__ef.WORLDS[{T}].name]={W}")
await ef(f"__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[{T}])")
if not W:
  for t,n in ((1.9,'k0'),(2.5,'k1'),(2.75,'k2'),(3.0,'k3'),(3.4,'k4'),(3.75,'k5')): await upto('charge',t,n)
for t,n in ((3.0,'k6'),(4.0,'k7'),(5.0,'k8')): await upto('tunnel',t,n)
for t,n in ((.2,'k9'),(.9,'k10'),(1.7,'k11')): await upto('out',t,n)
await steps(60,1/30); await shot('k12'); await ef("__ef.Ship.lookX=3.0;__ef.Ship.lookT=0"); await steps(2,1/30); await shot('k13'); print(await ef("[__ef.Ship.way,__ef.Ship.at.name,__ef.Ship.speed,__ef.Ship.alt]"))
