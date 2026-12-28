await steps(3); await ef("(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"); await steps(5)
for i in (17,20,23):
    await ef(f"__ef.go('jump',__ef.WORLDS[{i}])")
    for k in range(60):
        await steps(20,1/30)
        if not await ef("__ef.Jump.on||!!__ef.Jump.wait"): break
    print(i, await ef("__ef.Ship.at.name"), k)
