async def r(n):
    for i in range(4): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
await ef("__ef.setMode&&0"); await steps(3); await ef("document.getElementById('tip').style.display='none'")
i=0
for n,t in (('Proxima Centauri','rock'),('Ross 128','rock'),('Tau Ceti','rock'),('Fomalhaut','rock'),('Kepler-452','gas'),('55 Cancri','gas'),('Betelgeuse','star'),('Rigel','star'),('Proxima Centauri','star')):
    print(await ef(f"__ef.visit('{n}','{t}')")); await steps(40,1/30); await pg.wait_for_timeout(200); await ef("__ef.settle()"); await steps(3); await r('h%d'%i); i+=1
await ef("__ef.landfall(__ef.WORLDS[0])"); await steps(5); await ef("__ef.settle()"); await r('h9'); print(await ef("JSON.stringify([__ef.Ship.at.name,__ef.WORLDS[10].title,__ef.WORLDS[10].G,__ef.sunPos.length()])"))
