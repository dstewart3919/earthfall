# start-up, floating down to Jupiter, strike view and the end of Saturn, a rock on Neptune, and back to an Earth that kept its damage
import json
print('first load KB', await ef("Math.round(performance.getEntriesByType('resource').filter(e=>/assets/.test(e.name)).reduce((s,e)=>s+e.encodedBodySize,0)/1000)"), await ef("JSON.stringify(__ef.WORLDS.map(w=>w.awake))"))
await steps(3); await ef("__ef.Destroy.Weapons.asteroid(new __ef.V3(.5,-.8,.2).normalize())"); await steps(90,1/30)
I="JSON.stringify([__ef.Ship.at.name,Math.round(__ef.Ship.alt*100)/100,Math.round(__ef.Ship.speed*10)/10,__ef.Ship.auto,__ef.Ship.landed,document.getElementById('regime').textContent])"
await ef("__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[5])"); 
for q in range(200):
    await steps(6,1/30); await pg.wait_for_timeout(15)
    if q>20 and not await ef('__ef.Jump.on'): break
print(await ef(I)); await ef("__ef.auto('return')"); T=0
for k in range(500):
    await steps(20,0.05); T+=1
    if k==40: await ef('__ef.settle()'); await shot('y0')
    if await ef('__ef.Ship.heat')>.6 and T<9999: 
        if not await ef('window.__h'): await ef('window.__h=1'); await ef('__ef.settle()'); await shot('y1')
    if await ef('__ef.Ship.landed'): break
print('Jupiter down after',T,'s',await ef(I)); await steps(5); await ef('__ef.settle()'); await shot('y2')
await ef("__ef.setMode('strike')"); await steps(3); await ef("document.getElementById('bWorld').click()"); await steps(2); await shot("y3"); await ef("document.getElementById(\"dest\").hidden=true")
await ef("(async()=>{await __ef.look(__ef.WORLDS[6])})()"); await steps(5); await ef('__ef.settle()'); await shot('y4'); print(await ef('__ef.here().name'))
await ef("__ef.fire('asteroid')"); await steps(110,1/30); await ef('__ef.settle()'); await shot('y5')
for k in range(7):
    await ef("__ef.fire('cracker')"); await steps(170,1/30)
    if await ef('__ef.here().state.phase')!='alive': break
await steps(300,1/30); await shot('y6'); print(k,await ef('__ef.here().state.phase'))
await ef("__ef.setMode('flight');__ef.go('jump',__ef.WORLDS[0])"); 
for q in range(200):
    await steps(6,1/30); await pg.wait_for_timeout(15)
    if q>20 and not await ef('__ef.Jump.on'): break
await ef('__ef.settle()'); await shot('y7'); print(await ef(I), 'craters on Earth', await ef('__ef.Deform.list.length'))
await ef("__ef.raise(8)"); await ef("__ef.place(-14,-122,900,__ef.WORLDS[8]);__ef.face(__ef.WORLDS[8].C.clone().addScaledVector(__ef.Ship.pos.clone().sub(__ef.WORLDS[8].C),.8))"); await steps(2); await ef("__ef.fireFromShip()"); await steps(100,1/30); await ef('__ef.settle()'); await shot('y8')
