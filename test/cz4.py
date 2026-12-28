# landing on the comet, and its tail from far off
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
i=await ef("__ef.WORLDS.findIndex(w=>w.name=='comet')"); await ef(f"__ef.raise({i})"); await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}]),1)")
for k in range(5): await steps(4,1/30); await ef("__ef.settle()"); await pg.wait_for_timeout(300)
b=await ef("__ef.Comet.dbg?__ef.Comet.dbg().back:null"); print(b)
await shot('cu0')
for n,d in (('cu1',40),('cu2',400),('cu3',4000)):
    await ef(f"(()=>{{const S=__ef.Ship,w=S.at,b=new __ef.V3({b[0]},{b[1]},{b[2]}),s=new __ef.V3(0,0,1).cross(b).normalize();S.pos.copy(w.C).addScaledVector(s,w.R*{d}).addScaledVector(b,w.R*{d}*0.5);__ef.face(w.C.clone().addScaledVector(b,w.R*{d}*0.45));S.speed=0;S.throttle=0;S.snapCamera()}})()"); await steps(3,1/60); await shot(n)
await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}]),1)"); await steps(3); await ef("document.getElementById('bHome')&&document.getElementById('bHome').click()"); await ef("__ef.auto?__ef.auto('home'):0"); last=0
for k in range(90):
    await steps(20,1/30); a=await ef("[__ef.Ship.landed,+__ef.Ship.alt.toFixed(2),__ef.Ship.auto]")
    if k in (6,): await shot('cu4')
    if a[1]<60 and not last: last=1; await ef("__ef.settle()"); await shot('cu5')
    if a[0]: break
print('landing',k*20/30,a); await ef("__ef.settle()"); await steps(20,1/30); await shot('cu6')
