import os
# air that is hit, burnt off and thinned: the same picture whichever way the sunlight is added up (P: prefix)
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','ah'); await strike(); print(await ef('__ef.airInfo?__ef.airInfo.way:"old"'))
await view('near',20,10); await fire('comet',20,10) if await ef("!!__ef.here().end.Weapons.comet") else await fire('asteroid',20,10)
await run(5); await r(P+'0'); await run(4); await r(P+'1'); await view('wide',20,10,P+'2')
await ef("(__ef.here().state.atmoK=0.4,1)"); await steps(2,0.001); await r(P+'3'); await ef("(__ef.here().state.atmoK=0,1)"); await steps(2,0.001); await r(P+'4')
