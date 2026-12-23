# the destination panel, worlds in the sky, a jump to Mars from the ground, and the distance readout
import json
await steps(5); await shot('j0'); await ef("document.getElementById('bWorld').click()"); await steps(8); await shot('j1'); print('mars sun', await ef("__ef.sunPos.length()"))
await ef("document.getElementById('dest').hidden=true;__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[2])")
await steps(60,1/30); await ef('__ef.settle()'); await shot('j2'); await steps(16,1/30); await shot('j3'); await steps(20,1/30); await shot('j4'); await steps(50,1/30); await shot('j5')
for k in range(60):
    await steps(5,1/30)
    if await ef("__ef.Jump.phase")=='out': break
print('tunnel frames', k, await ef('JSON.stringify([__ef.Ship.at.name,__ef.Ship.alt,__ef.Ship.speed])'))
await steps(12,1/30); await ef('__ef.settle()'); await shot('j6'); await steps(14,1/30); await shot('j7'); await steps(60,1/30); await ef('__ef.settle()'); await shot('j8')
