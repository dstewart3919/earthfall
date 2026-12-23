# clouds: below, beside, inside, above, low sun, from 200 km
await steps(3)
await ef("window.H=(k=60,d=0)=>{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize(),t=new __ef.V3(-u.y,u.x,0).normalize();__ef.face(S.pos.clone().addScaledVector(t,-k).addScaledVector(u,d))}")
async def v(lat,lon,alt,n,k=60,d=0,s='-'):
    await ef(f"__ef.place({lat},{lon},{alt})"); await steps(1); await ef(f"H({k},{d})"); await steps(2); await ef('__ef.settle()'); await shot(n)
await v(33.5,-60,1.4,'c0',60,10); await v(33.5,-60,7.5,'c1',60,0); await v(33.5,-60,12.5,'c2',60,-9); await v(34,-61,9.5,'c3',-60,-4); await v(35,-58,30,'c4',60,-26); await v(38,-60,300,'c5',60,-40)
print(await ef("(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4);let s=0;for(let i=0;i<4;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);s+=performance.now()-t}return Math.round(s/4)})()"))
