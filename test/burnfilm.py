# the engines from close behind, from the side and from outside, at each throttle: P prefix, HS heights (km), TH throttles (b: boost)
import os
P=os.environ.get('P','b_'); HS=[float(x) for x in os.environ.get('HS','8,400').split(',')]; TH=os.environ.get('TH','0,0.3,1,b').split(','); VIEWS=os.environ.get('VIEWS','back,side').split(',')
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
LAT=os.environ.get('LAT','20'); LON=os.environ.get('LON','-100')
for h in HS:
    await ef(f"(__ef.place({LAT},{LON},{h},__ef.WORLDS[0]),__ef.Ship.landed=false,1)"); await steps(2,1/30); await ef("__ef.settle()")
    for t in TH:
        k='1' if t=='b' else t
        await ef(f"(()=>{{const S=__ef.Ship;S.throttle={k};S.speed={1 if h<50 else 30}*{k};__ef.input&&(__ef.input.boost={'true' if t=='b' else 'false'});window.__boost={'true' if t=='b' else 'false'};return 1}})()")
        if t=='b': await pg.keyboard.down('Space')
        await steps(45,1/30)
        for v in VIEWS:
            x,y,z={'back':(0.35,0.12,0.13),'side':(1.45,0.1,0.2),'far':(0.0,0.0,0.19)}[v]
            await ef(f"(()=>{{const S=__ef.Ship;S.lookX={x};S.lookY={y};S.lookT=0;return 1}})()"); await steps(12,1/60)
            await ef(f"(()=>{{const S=__ef.Ship;S.lookX={x};S.lookY={y};S.lookT=0;return 1}})()"); await steps(1,1/60); await shot(f"{P}{v}_{int(h)}_{t}"); 
        print(h,t,await ef("[__ef.Ship.burn.toFixed(2),__ef.Ship.speed.toFixed(2),__ef.Ship.hard,__ef.Ship.alt.toFixed(1)]"))
        if t=='b': await pg.keyboard.up('Space')
