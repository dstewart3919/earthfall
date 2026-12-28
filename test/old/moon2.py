await ef('__ef.raise(1)')
await steps(3); await ef("__ef.setMode('strike')"); await steps(3); await ef("__ef.look(__ef.WORLDS[1]); __ef.WORLDS[1].end.orbit.dist=6371*2.6"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('m1')
await ef("__ef.WORLDS[1].end.orbit.dist=6371*1.35;__ef.WORLDS[1].end.orbit.yaw+=0.6"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('m2')
await ef("__ef.setMode('flight'); __ef.place(0.67,150,60,__ef.WORLDS[1]); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(0,-30,-14)))"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('m3')
await ef("__ef.place(0.67,150,0.03,__ef.WORLDS[1]); __ef.face(__ef.Ship.pos.clone().add(new __ef.V3(0,-30,0)))"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('m4')
await ef("__ef.setMode('strike'); __ef.WORLDS[1].end.orbit.dist=6371*2.6"); await steps(3)
await ef("__ef.fire('asteroid',__ef.WORLDS[1].eye.clone().normalize())"); await steps(200); await ef('__ef.settle()'); await steps(2); await shot('m5')
await ef("__ef.setMode('flight'); __ef.place(40.78,-73.96,400); __ef.face(__ef.WORLDS[1].C)"); await steps(2); await ef("__ef.setMode('flight');__ef.auto('moon')"); await shot('m6')
import time
t=0
for k in range(400):
    await steps(30); t+=.5
    if k%16==0: print(round(t),await ef('JSON.stringify([Math.round(__ef.Ship.alt),Math.round(__ef.Ship.speed),__ef.Ship.at.name,__ef.Ship.auto])'))
    if not await ef('__ef.Ship.auto'): break
print('arrived',t,await ef('JSON.stringify(__ef.info())')); await ef('__ef.settle()'); await steps(2); await shot('m7')
await ef("__ef.auto('return')")
for k in range(500):
    await steps(30); t+=.5
    if await ef('__ef.Ship.landed'): break
print('landed',t,await ef('JSON.stringify(__ef.info())')); await ef('__ef.settle()'); await steps(2); await shot('m8')
