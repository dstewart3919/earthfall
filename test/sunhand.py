# into the sun and out again by hand, no button; and skimming level over it must not sink in
S="__ef.WORLDS[10]"
await steps(3); await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(6,1/30)
async def aim(h,dn): await ef(f"(()=>{{const S=__ef.Ship,w={S};{'__ef.place(12,40,%s,w);S.landed=false;S.auto=null;S.speed=100;'%h if h else ''}const u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,{dn}));S.throttle=1;S.snapCamera();return 1}})()")
Q="[Math.round(__ef.Ship.alt),Math.round(__ef.Ship.speed),__ef.Ship.under,__ef.Ship.auto,__ef.Ship.regime(),document.getElementById('bDive').hidden,document.getElementById('tip').textContent.slice(0,60)]"
await aim(9000,-1500)
for i in range(2200):
    await steps(1,1/20)
    if i%8==0 and i<80 or i%100==0: print(round(i/20,1),await ef(Q))
    if i==60: await shot('sh0')
    if await ef("__ef.Ship.alt<-640000"): break
await shot('sh1'); print('deep at',i/20,await ef(Q)); await aim(0,1500)
for j in range(2400):
    await steps(1,1/20)
    if await ef("__ef.Ship.alt>2500"): break
print('out by hand after',j/20,await ef(Q)); await aim(650,0)
await steps(200,1/20); print('level at 650 for 10 s',await ef(Q))
