await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.blowUp()")
for i in range(3): await steps(250,1/30); print(await ef('JSON.stringify(__ef.Destroy.stats())'), await ef("matchMedia('(pointer:coarse)').matches||innerWidth<720"))
