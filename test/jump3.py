import sys
await steps(3); await ef('__ef.warm.then(()=>1)')
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def upto(p,t,n=None):
    for k in range(400):
        await steps(1,1/30)
        if await ef(f"__ef.Jump.phase=='{p}'&&__ef.Jump.t>={t}"): break
        if k%50==49: await pg.wait_for_timeout(300)
    if n: await shot(n)
await ef("__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[1])"); await upto('charge',2.0,'j0'); await upto('charge',2.45,'j1'); await upto('tunnel',1.2,'j2'); await upto('tunnel',3.2,'j3'); await upto('tunnel',5.3,'j4'); await upto('out',.6,'j5'); await upto('out',1.2,'j6'); await steps(60,1/30); await shot('j7'); print(await ef("[__ef.Ship.way,__ef.Ship.speed,__ef.Ship.alt,__ef.Ship.throttle]"))
