await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
import os
T=int(os.environ.get('W','5')); W=f"__ef.WORLDS[{T}]"
await ef(f"{W}.raise()"); await ef(f"__ef.landfall({W},null)"); await steps(3)
await ef(f"(()=>{{const w={W},u=w.outw(w.sun.clone().applyAxisAngle(new __ef.V3(0,0,1),.9)).normalize(),S=__ef.Ship;S.pos.copy(w.C).addScaledVector(u,w.R+6);S.auto='dive';S.drift=0;S.speed=1;S.snapCamera();}})()"); await steps(2); await ef("__ef.settle()")
want=[8,1,-6,-22,-50,-95,-240,-700,-3000,-9000,-13900]; n=0
for i in range(3600):
    await steps(1,1/20 if n<6 else 1/15)
    a=await ef("__ef.Ship.alt")
    if n<len(want) and a<want[n]: await shot(f'd{n}'); print(n,round(a,1),await ef("[__ef.Ship.speed.toFixed(2),__ef.Ship.regime(),__ef.Depths.line(),__ef.Depths.now.k,state_=__ef.state.t|0]")); n+=1
    if n>=len(want): break
await steps(150,1/20); print(await ef("[__ef.Ship.alt,__ef.Ship.auto,__ef.Ship.speed]")); await shot(f'd{n}')
await ef("__ef.Ship.auto='launch'"); 
for i in range(4000):
    await steps(1,1/15)
    if await ef("__ef.Ship.alt>300"): break
print('out',i/15,await ef("[__ef.Ship.alt,__ef.Ship.under,__ef.Ship.auto]"))
