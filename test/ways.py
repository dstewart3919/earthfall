await steps(3); await ef('__ef.warm.then(()=>1)')
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(i,ways,nm):
    await ef(f"__ef.WORLDS[{i}].raise()"); 
    for w in ways:
        await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)"); way=await ef("__ef.Ship.way")
        for k in range(54): await ef("__ef.Ship.speed*=Math.exp(-1/33);__ef.Ship.drift&&0"); await steps(1,1/30)
        await ef("__ef.Ship.pos.addScaledVector(__ef.Ship.f,0)"); await ef("__ef.settle()"); await shot(nm+w); print(nm,w,way,await ef("[__ef.Ship.speed,__ef.Ship.alt]"))
await go(0,'0123','e'); await go(6,'0','s'); await go(2,'01','m')
