import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
WS=os.environ['WS'].split(','); WI=int(os.environ.get('WORLD','0')); LA=float(os.environ.get('LAT','20')); LO=float(os.environ.get('LON','-100')); P=os.environ.get('P','w')
await strike(WI)
if os.environ.get('SUNSIDE'):
    v=await ef("(()=>{const s=__ef.here().toLocal?__ef.here().sun.clone():__ef.here().sun.clone();return [Math.asin(s.z/s.length())*57.3,Math.atan2(s.y,s.x)*57.3]})()"); LA=v[0]*0.6+8; LO=v[1]+25; print('sun side',LA,LO)
for k,w in enumerate(WS):
    if k: await rebuild()
    await view('over',LA,LO); await pick(w)
    if w in HOLDS: await hold(3,dx=30,dy=10); await r(f'{P}{k}a'); await run(6)
    elif w=='slice':
        await pg.mouse.move(60,330); await pg.mouse.down(); await steps(1,1/30); await pg.mouse.move(330,500,steps=4); await steps(1,1/30); await pg.mouse.up(); await run(4); await r(f'{P}{k}a'); await run(16)
    else: await tap(); await run(3.5); await view('over',LA,LO); await r(f'{P}{k}a'); await run(8)
    await view('near',LA,LO,f'{P}{k}b'); print(w, await st())
