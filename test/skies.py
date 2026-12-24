# the Earth's sky through a day: noon, low sun, sunset, dusk, night with the Moon up, the Milky Way; then the others from close to the ground
await steps(3); await ef('__ef.warm'); await ef('__ef.raise(1)')
F="(k,up=0)=>{const S=__ef.Ship,s=__ef.sunPos.clone().sub(S.pos).normalize(),u=S.pos.clone().sub(S.at.C).normalize();s.addScaledVector(u,-s.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(s,k*60).addScaledVector(u,up*60))}"
async def v(lat,lon,alt,n,k=1,up=0,w=0):
    await ef(f"__ef.place({lat},{lon},{alt},__ef.WORLDS[{w}])"); await steps(1); await ef(f"({F})({k},{up})"); await steps(12); await ef('__ef.settle()'); await shot(n)
await v(5,-41.5,.4,'t0',1,.12); await v(5,-35,.4,'t1',1,.12); await v(5,-22,.4,'t2',1,.12); await v(5,-15,.4,'t3',-1,.5)
for i in (3,4,5,6,8): await ef(f'__ef.raise({i})')
await v(-10,-110,.3,'t4',-1,.02,3); await v(2,-128,.6,'t5',-1,.05,4); await v(-22,-100,60,'t6',1,-.12,5); await v(-20,-110,900,'t7',-1,-.5,5); await v(-14,-122,3,'t8',-1,0,8)
