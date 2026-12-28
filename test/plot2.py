await steps(3); await ef('__ef.warm.then(()=>1)'); R="document.getElementById('regime').textContent"
await ef("__ef.place(40.78,-73.96,.01);__ef.Ship.landed=true;__ef.go('jump',__ef.WORLDS[4])"); last=None
for k in range(2500):
    await steps(1,1/12)
    if k%6==0: await pg.wait_for_timeout(30)
    s=await ef(f"[{R},__ef.Jump.phase,__ef.Jump.wait?__ef.Jump.wait.name:null,__ef.Ship.at.name]")
    if s!=last: print(k,s,await ef("Math.round(__ef.Ship.alt)")); last=s
    if s[3]=='venus' and not await ef("__ef.Jump.on"): break
print('end',k,await ef("[__ef.Ship.at.name,__ef.Ship.alt,__ef.mapInfo]"))
