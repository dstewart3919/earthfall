import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
# low over the ground of each kind of world with ground, looking down the slope: the close-up materials. For comparing two builds
P=os.environ.get('P','n'); WL=[int(x) for x in os.environ.get('WL','0,1,2,3,4,12').split(',')]
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for wi in WL:
    W=f"__ef.WORLDS[{wi}]"; await ef(f"__ef.raise({wi}).then(()=>1)"); await pg.wait_for_timeout(1500)
    v=await ef(f"(()=>{{const s={W}.sun.clone();return [Math.asin(s.z/s.length())*57.3,Math.atan2(s.y,s.x)*57.3]}})()"); LA=v[0]*0.5+12; LO=v[1]+30
    for alt,tag in ((1.2,'c'),(40,'d')):
        await ef(f"__ef.place({LA},{LO},{alt},{W})"); await ef(f"(()=>{{const S=__ef.Ship,w={W},u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,-260));S.landed=false;S.throttle=0;S.snapCamera&&S.snapCamera()}})()")
        for k in range(5): await steps(5,0.0005); await ef("__ef.settle()"); await pg.wait_for_timeout(500)
        await steps(20,0.0005); await r(f'{P}{wi}{tag}')
    print(wi, await ef("__ef.here().name"), await ef("__ef.Ship.alt"))
