import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','sd'); S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(6,1/30)
await ef(f"(()=>{{__ef.place(12,40,9000,{S});const S=__ef.Ship,w={S},u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,-500));S.landed=false;S.auto='dive';S.snapCamera()}})()")
want=eval(os.environ.get('WANT','[900,250,-400,-9000,-90000,-180000,-206000,-300000,-450000,-560000,-630000]')); n=0
for i in range(2600):
    await steps(1,1/20)
    a=await ef("__ef.Ship.alt")
    if n<len(want) and a<want[n]: await r(f'{P}{n:02d}'); print(n,round(a),round(i/20,1),'s',await ef("[Math.round(__ef.Ship.speed),__ef.Ship.regime(),__ef.Depths.line(),+__ef.Depths.now.k.toFixed(2)]")); n+=1
    if n>=len(want): break
await steps(200,1/20); await r(f'{P}{n:02d}'); print('end',await ef("[__ef.Ship.alt,__ef.Ship.auto,__ef.Ship.speed,__ef.Ship.regime()]"))
await ef("__ef.Ship.auto='launch'")
for i in range(3000):
    await steps(1,1/15)
    if await ef("__ef.Ship.alt>2000"): break
print('out',i/15,await ef("[__ef.Ship.alt,__ef.Ship.under,__ef.Ship.auto,__ef.Depths.now.k]"))
