import json
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef(open('test/_timing.js').read()); await ef("(__ef.state.sharp=true,1)")
await ef("(__ef.place(36,-112,600),__ef.Ship.snapCamera(),1)"); await steps(3,0.001); await ef("(__T.begin(),1)")
for k in range(24): await ef("(__ef.step(1,1/60),__ef.render(),1)"); await pg.wait_for_timeout(120)
r=json.loads(await ef("JSON.stringify(__T.end())"))
for f in r['functions']:
    if 'sharp' in f['name']: print('got',f['name'],f['calls'],round(f['all'],1),'worst',round(f['most'],1))
