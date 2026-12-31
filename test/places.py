# the autopilot to a place on the Earth: TO=name. Pictures pl_*
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3)
T=os.environ.get('TO','Etna')
if os.environ.get('ON'): await ef("(async()=>{const W=__ef.WORLDS.find(w=>w.name==='"+os.environ['ON']+"');await __ef.raise(__ef.WORLDS.indexOf(W));__ef.place(10,20,300,W);__ef.Ship.landed=false;__ef.Ship.snapCamera();return 1})()"); await steps(5)
await ef("document.querySelector('#bFly')?1:0"); 
await ef("(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Fly to/.test(b.textContent));b.click();return 1})()"); await steps(2); await shot('pl_menu0')
await ef("(()=>{const b=[...document.querySelectorAll('#destRows button')][0];b.click();return 1})()"); await steps(2); await shot('pl_menu1')
print(await ef(f"(()=>{{const r=[...document.querySelectorAll('#destRows .drow')].find(r=>r.querySelector('b').textContent==='{T}');r.querySelector('button').click();return __ef.Ship.auto}})()"))
t=0
for i in range(40):
    await steps(150,1/30); t+=5
    s=json.loads(await ef("JSON.stringify([__ef.Ship.auto,+__ef.Ship.alt.toFixed(2),+__ef.Ship.speed.toFixed(2),__ef.Ship.regime()])"))
    if i in(2,6,10): await shot(f'pl_{i:02d}')
    if i%4==0 or not s[0]: print(t,s)
    if not s[0]: break
await steps(30,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),1500))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(5); await shot('pl_99')
