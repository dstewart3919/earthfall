await steps(3); await ef('__ef.settle()'); await steps(2,0.05); await shot('m0')
await ef("__ef.Ship.pos.copy(__ef.sunPos).multiplyScalar(1-230000/1.5e6); __ef.face(__ef.sunPos)"); await steps(200); await shot('m1')
print(await ef('JSON.stringify(__ef.info())'))
