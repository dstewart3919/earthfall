await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
E="__ef.WORLDS[16]"
await ef(f"__ef.landfall({E},null)"); await steps(60,1/30); await shot('e0'); print(await ef("[__ef.Ship.at.name,__ef.Ship.regime(),__ef.Ship.speed]"))
await ef("__ef.Ship.throttle=1;__ef.Ship.boost=true"); n=1
for i in range(700):
    await steps(1,1/20); z=await ef("__ef.Edge.U.uO.value.z")
    if (n==1 and z>-.45) or (n==2 and z>-.12) or (n==3 and z>.02) or (n==4 and z>.35): await shot(f'e{n}'); print(n,z,i/20,await ef("__ef.Ship.regime()")); n+=1
    if n>4: break
await ef("__ef.Ship.throttle=0;__ef.Ship.boost=false;__ef.Ship.lookX=3.1;__ef.Ship.lookT=0;__ef.Ship.speed=0"); await steps(1); await ef("__ef.Ship.lookX=3.1;__ef.Ship.lookT=0"); await steps(1); await shot('e5')
await ef("__ef.landfall(__ef.WORLDS[0],null)"); await steps(3); print(await ef("__ef.Ship.at.name")); await ef(f"__ef.landfall({E},null)"); await steps(2); await ef("__ef.openMap()"); 
for i in range(60): await ef("__ef.mapFrame&&__ef.mapFrame(1/20)")
await shot('e6')
