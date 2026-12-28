await steps(3); await ef('__ef.warm.then(()=>1)'); R="document.getElementById('regime').textContent"
await ef("__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[2])"); await steps(3); print('1',await ef(f"[{R},__ef.Jump.phase]")); await shot('w0')
await ef("document.getElementById('bWorld').click()"); await steps(3); print('called off',await ef(f"[{R},__ef.Jump.phase,!!__ef.Jump.wait]"))
await pg.wait_for_timeout(9000); await ef("__ef.go('jump',__ef.WORLDS[2])"); await steps(3); print('ready now: at once',await ef(f"[{R},__ef.Jump.phase]"))
async def ride(name):
    for k in range(1500):
        await steps(1,1/12)
        if k%6==0: await pg.wait_for_timeout(40)
        if k>20 and not await ef("__ef.Jump.on||__ef.Jump.wait"): break
    print(name,k,await ef("[__ef.Ship.at.name,__ef.Ship.at.awake,__ef.Ship.alt]"))
await ride('mars'); await ef("__ef.Ship.auto='return'"); 
await ef("__ef.landfall(__ef.WORLDS[0],null);__ef.place(40.78,-73.96,.01);__ef.Ship.landed=true;__ef.go('jump',__ef.WORLDS[4])"); await steps(3); print(await ef(R)); await ride('venus from the ground')
await ef("__ef.goStar(__ef.Galaxy.find('Sirius')?__ef.Galaxy.find('Sirius').s:null,'rock')") if False else None
