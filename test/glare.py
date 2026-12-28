import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','g'); S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(10,1/30)
async def at(alt,expr,n):
    await ef(f"__ef.place(12,40,{alt},{S})"); await ef(f"(()=>{{const S=__ef.Ship,w={S},u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize(),r=new __ef.V3().crossVectors(f,u);__ef.face(S.pos.clone(){expr});S.landed=false;S.throttle=0.2;S.snapCamera()}})()")
    await steps(90,1/30); await r(n)
await at(250000,".addScaledVector(f,900).addScaledVector(u,-150)",P+'0')   # along the surface: the star below
await at(250000,".addScaledVector(u,-900)",P+'1')                           # straight at it
await at(250000,".addScaledVector(u,900)",P+'2')                            # straight away: behind
await at(250000,".addScaledVector(f,600).addScaledVector(r,700).addScaledVector(u,300)",P+'3')
await at(620,".addScaledVector(f,900).addScaledVector(u,-260)",P+'4')
print(await ef("JSON.stringify([__ef.Post.uF.uHot.value,__ef.Post.uF.uHotP.value.toArray(),__ef.Post.uF.uHotBack.value])"))
