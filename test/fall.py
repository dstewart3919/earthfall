import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','fa'); H="__ef.WORLDS[24]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(__ef.landfall({H},null),1)"); await steps(6,1/30)
await ef(f"(()=>{{const w={H},S=__ef.Ship,k=w.R*0.07;S.pos.copy(w.C).add(new __ef.V3(9,2.2,-1.5).multiplyScalar(k));__ef.face(w.C.clone());S.speed=0;S.throttle=0;S.snapCamera()}})()"); await steps(3,1/30)
print(await ef("[document.getElementById('bDive').hidden,document.getElementById('bDive').textContent]")); await ef("document.getElementById('bDive').click()")
want=[2.6,2.0,1.6,1.4,1.25,1.15,1.08,1.04,1.02,1.006,1.002]; n=0; j=0; tj=[0.1,1.0,2.3,3.6,4.8]; m=0
for i in range(1400):
    await steps(1,1/30)
    s=await ef("[__ef.Plunge.Fall.r,__ef.Jump.phase,__ef.Jump.t,__ef.Ship.regime(),document.getElementById('bDive').textContent,document.getElementById('bDive').hidden,__ef.Jump.near]")
    if n<len(want) and s[0]<want[n] and not s[1]: await r(f'{P}{n:02d}'); print(n,round(s[0],3),round(i/30,1),s[3:6]); n+=1
    if s[1]:
        j+=1
        if m<len(tj) and j/30>=tj[m]: await r(f'{P}{20+m}'); print(20+m,s[1],round(s[2],2),s[6]); m+=1
    if j and not s[1]: break
print('out',await ef("[__ef.Ship.at.name,__ef.Ship.regime(),__ef.Ship.speed,__ef.Plunge.Fall.on,__ef.Ship.pos.distanceTo(__ef.Ship.at.C)/__ef.Ship.at.R]")); await steps(30,1/30); await r(P+'40')
