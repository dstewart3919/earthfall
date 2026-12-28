import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','sk'); W=f"__ef.WORLDS[{os.environ.get('W','0')}]"
await steps(3)
if os.environ.get('W'): await ef(f"{W}.raise()"); await ef(f"__ef.landfall({W},null)"); await steps(3)
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(()=>{{const w={W},s=w.outw(w.sun.clone().applyAxisAngle(new __ef.V3(0,0,1),-.9)).normalize(),S=__ef.Ship;S.landed=false;S.pos.copy(w.C).addScaledVector(s,w.R+{os.environ.get('ALT','400')});const t=new __ef.V3(0,0,1).cross(s).normalize();__ef.face(S.pos.clone().addScaledVector(t,900));S.throttle=1;S.speed=12;S.snapCamera()}})()"); await steps(5,1/30); await ef("__ef.settle()")
print(await ef("[document.getElementById('bDive').hidden,document.getElementById('bDive').textContent]"))
if os.environ.get('HAND'): await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize();__ef.face(S.pos.clone().addScaledVector(S.f,900).addScaledVector(u,-200));S.throttle=1;S.boost=true;S.snapCamera()})()")
else: await ef("document.getElementById('bDive').click()")
n=0; was=None; k=0
for i in range(int(float(os.environ.get('T','70'))*30)):
    await steps(1,1/30)
    s=await ef("[__ef.Skip.Skip.phase,__ef.Skip.Skip.n,+__ef.Ship.alt.toFixed(1),+__ef.Ship.speed.toFixed(2),+__ef.Ship.heat.toFixed(2),__ef.Ship.auto,__ef.Ship.regime()]")
    if s[0]!=was: print(round(i/30,1),s); was=s[0]; k=0
    k+=1
    if s[1]<=2 and ((s[0]=='touch' and k in (12,24,36)) or (s[0]=='arc' and k in (20,90,150))) and n<14: await r(f'{P}{n:02d}'); n+=1
    if not os.environ.get('HAND') and s[5] is None and i>60: break
print('end',s)
