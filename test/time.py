# time: a day goes by, sunrise and midnight, an eclipse from New York and from orbit, the Moon's face, an eclipse of the Moon
async def see(n): await pg.wait_for_timeout(150); await ef('__ef.settle()'); await steps(1,1/60); await shot(n)
await ef("__ef.raise(1)"); await steps(3); await see('t0')
print(await ef("JSON.stringify([__ef.Clock.t,__ef.WORLDS[1].C.toArray().map(Math.round)])"))
await ef("__ef.place(40.7,-74,0.6)"); await ef("__ef.timeTo('noon')"); await steps(150,1/30); await see('t1'); await ef("__ef.timeTo('night')"); await steps(150,1/30); await see('t2'); await ef("__ef.timeTo('rise')"); await steps(150,1/30); await ef("__ef.face(__ef.sunPos)"); await see('t3')
await ef("__ef.timeTo('eclipse')"); await steps(155,1/30)
for i in range(6):
    await ef("__ef.face(__ef.sunPos)"); await see('u%d'%i); print(i,await ef("JSON.stringify([__ef.Clock.t.toFixed(4),__ef.share(__ef.WORLDS[0],__ef.eye).toFixed(3),__ef.fx.exposure.toFixed(2)])")); await steps(90,1/30)
await ef("__ef.Clock.rate=0"); await ef("__ef.place(40.7,-74,9000)"); await ef("__ef.face(new __ef.V3())"); await see('u6')
await ef("__ef.Clock.rate=0;__ef.Clock.to=null"); await ef("__ef.setMode('strike')"); await steps(2); await ef("__ef.look(__ef.WORLDS[1])"); await steps(4); await ef("__ef.Clock.rate=21600"); await steps(200,1/30); await see('u7'); print(await ef("JSON.stringify([__ef.WORLDS[1].spin,__ef.Clock.t])"))
