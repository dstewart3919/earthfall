import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
# one picture from orbit (sunlit side) and one from low down for every kind of world: for comparing two builds
P=os.environ.get('P','n'); WL=[int(x) for x in os.environ.get('WL','0,1,2,3,4,5,6,9,12').split(',')]
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for wi in WL:
    await strike(wi)
    v=await ef("(()=>{const s=__ef.here().sun.clone();return [Math.asin(s.z/s.length())*57.3,Math.atan2(s.y,s.x)*57.3]})()"); LA=v[0]*0.6+8; LO=v[1]+25
    await view('close',LA,LO)
    for k in range(4): await steps(6,0.0005); await ef("__ef.settle()"); await pg.wait_for_timeout(500)
    await steps(20,0.0005); await r(f'{P}{wi}a')
    await view('rim',LA,LO+50)
    for k in range(3): await steps(6,0.0005); await ef("__ef.settle()"); await pg.wait_for_timeout(400)
    await steps(20,0.0005); await r(f'{P}{wi}b')
    print(wi, await ef("__ef.here().name"), await ef("__ef.renderer.info.programs.length"))
