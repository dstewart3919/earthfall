import json, os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','f')
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
Q="JSON.stringify((S=>[+S.wy.toFixed(2),+S.bank.toFixed(2),+(S.slip*57.3).toFixed(1),Math.round(S.speed*100)/100,+S.ga.toFixed(2),+S.gx.toFixed(2),+S.fovK.toFixed(1)])(__ef.Ship))"
async def run(alt,tag):
    await ef(f"(__ef.place(30,-40,{alt}),__ef.Ship.landed=false,__ef.Ship.throttle=1,__ef.Ship.stick.x=0,__ef.Ship.stick.y=0,__ef.Ship.boost=false,1)"); await steps(240,1/60)
    f0=await ef("__ef.Ship.f.toArray()"); print(tag,'straight',await ef(Q))
    await pg.keyboard.down("d")
    for t in (0.1,0.3,0.6,1.0,2.0):
        n=round((t-(0 if t==0.1 else [0.1,0.3,0.6,1.0][[0.3,0.6,1.0,2.0].index(t)]))*60); await steps(n,1/60); print(tag,f'  stick held {t}s [turn,bank,slip deg,speed,ga,gx,fov]',await ef(Q))
    await r(P+tag+'a'); f1=await ef("__ef.Ship.f.toArray()"); import math; print(tag,'  turned',round(math.degrees(math.acos(max(-1,min(1,sum(a*b for a,b in zip(f0,f1)))))),1),'deg in 2 s')
    await pg.keyboard.up("d")
    for t in (0.2,0.5,1.0): await steps(round({0.2:12,0.5:18,1.0:30}[t]),1/60); print(tag,f'  let go {t}s',await ef(Q))
    await ef("(__ef.Ship.boost=true,1)"); await steps(12,1/60); print(tag,'  boost 0.2s',await ef(Q)); await r(P+tag+'b'); await steps(60,1/60); print(tag,'  boost 1.2s',await ef(Q))
    await ef("(__ef.Ship.boost=false,__ef.Ship.throttle=0,1)"); await steps(30,1/60); print(tag,'  throttle off 0.5s',await ef(Q))
await run(6,'air'); await run(4000,'space')
