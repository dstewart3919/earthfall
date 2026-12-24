await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
print(await ef("__ef.visit('Betelgeuse','star')")); await steps(20,1/30); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(20,1/30); await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(500,1/30); await shot('b0'); await steps(150,1/30); await shot('b1')
# leave the wreck and go home: nothing gold may follow
await ef("__ef.visit('Sirius','star')"); await steps(20,1/30); await shot('b2'); print(await ef("[__ef.WORLDS[10].state.phase,__ef.Star.pair.on]"))
await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(200,1/30); await ef("__ef.landfall(__ef.WORLDS[2])"); await steps(10,1/30); await shot('b3'); print(await ef("[__ef.WORLDS[10].state.phase,__ef.Star.pair.on]"))
