# autopilot to Mars and the Moon, landing on Mars, hitting and destroying Mars
import json
await steps(3)
I="JSON.stringify([__ef.Ship.at.name,Math.round(__ef.Ship.alt*1000)/1000,Math.round(__ef.Ship.speed*100)/100,__ef.Ship.auto,__ef.Ship.landed,document.getElementById('far').textContent,document.getElementById('regime').textContent])"
await ef("__ef.place(30,-60,300);__ef.go('fly',__ef.WORLDS[2])"); T=0
for k in range(300):
    await steps(100,0.05); T+=5
    if k in (2,6,30,100): print(T,'s',await ef(I))
    if k==30: await ef('__ef.settle()'); await shot('v0')
    if not await ef('__ef.Ship.auto'): break
print('Mars reached after',T,'s',await ef(I)); await ef('__ef.settle()'); await shot('v1')
await ef("__ef.auto('return')"); hot=0; T=0
for k in range(400):
    await steps(20,0.05); T+=1; h=await ef('__ef.Ship.heat')
    if h>0.5 and not hot: hot=1; await ef('__ef.settle()'); await shot('v2'); print('heat',h,await ef(I))
    if k%30==0: print(T,await ef(I))
    if await ef('__ef.Ship.landed'): break
print('landed on Mars after',T,'s',await ef(I)); await steps(3); await ef('__ef.settle()'); await shot('v3')
await ef("__ef.place(20,100,300);__ef.go('fly',__ef.WORLDS[1])"); T=0
for k in range(60):
    await steps(20,0.05); T+=1
    if not await ef('__ef.Ship.auto'): break
print('Moon after',T,'s',await ef(I))
await ef("__ef.go('jump',__ef.WORLDS[2])"); await steps(200,0.05); print('jumped',await ef(I))
await ef("__ef.setMode('strike')"); await steps(5); await ef('__ef.settle()'); await shot('v4')
D="(()=>{const e=__ef.WORLDS[2].eye.clone().normalize();return e})()"
await ef("__ef.fire('asteroid')"); await steps(66,1/30); await shot('v5'); await steps(60,1/30); await ef('__ef.settle()'); await shot('v6')
for k in range(6):
    await ef("__ef.fire('cracker')"); await steps(170,1/30)
    p=await ef('__ef.here().state.phase'); print(k,p,await ef('__ef.here().state.integ'))
    if p!='alive': break
await steps(300,1/30); await shot('v7'); await steps(200,1/30); await shot('v8'); print(await ef('JSON.stringify(__ef.WORLDS.map(w=>[w.name,w.state.phase]))'))
await ef("document.getElementById('bRebuild').click()"); await steps(4); print('rebuilt',await ef('__ef.here().state.phase'))
