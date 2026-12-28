# the strike weapons as they look: WS = names, AT = seconds after firing, P = prefix, WI = world, LA/LO = where, VIEW = bookmark
import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
WS=os.environ.get('WS','laser,powerful,mega,cryo,arc').split(','); AT=[float(x) for x in os.environ.get('AT','0.3,1,2.2').split(',')]; P=os.environ.get('P','b'); WI=int(os.environ.get('WI','0')); LA=float(os.environ.get('LA','20')); LO=float(os.environ.get('LO','-100')); VIEW=os.environ.get('VIEW','over')
await strike(WI); await ef("__ef.warm.then(()=>1)")
for k,w in enumerate(WS):
    if k: await rebuild()
    await view(VIEW,LA,LO); await pick(w); t=0
    if w in HOLDS:
        await pg.mouse.move(195,422); await pg.mouse.down()
        for i,a in enumerate(AT):
            n=round((a-t)*30)
            for j in range(n): await pg.mouse.move(195+18*(t+j/30),422+8*(t+j/30)); await steps(1,1/30)
            t=a; await shot(f'{P}{k}{i}')
        await pg.mouse.up(); await steps(1,1/30)
    else:
        await fire(w,LA,LO)
        for i,a in enumerate(AT): await steps(round((a-t)*30),1/30); t=a; await shot(f'{P}{k}{i}')
    print(w,await st())
