await steps(3); await ef('__ef.warm.then(()=>1)')
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def upto(p,t,n=None):
    for k in range(500):
        await steps(1,1/30)
        if await ef(f"__ef.Jump.phase=='{p}'&&__ef.Jump.t>={t}"): break
        if k%25==24: await pg.wait_for_timeout(250)
    if n: await shot(n)
await ef("__ef.place(30,-60,300)")
i=0
for T,spot in ((10,'null'),(11,'null'),(13,'null'),(12,"'belt'"),(0,'null'),(9,'null')):
    await ef(f"__ef.go('jump',__ef.WORLDS[{T}],{spot})"); await pg.wait_for_timeout(1500)
    await upto('tunnel',3.6,f'm{i}'); await upto('tunnel',5.2,f'm{i+1}'); await upto('out',.8,f'm{i+2}'); await steps(60,1/30); await shot(f'm{i+3}'); print(T,await ef("[__ef.Ship.way,__ef.Ship.at.name,__ef.Ship.speed,__ef.Ship.alt,__ef.Jump.phase]")); i+=4
