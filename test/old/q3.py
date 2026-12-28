exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
async def pair(a,b):
    await r(a); await ef("__ef.here().Lava.U.uLvN.value=0"); await shot(b)
await strike(); await view('over',20,-100)
await fire('asteroid',20,-100); await run(6); await view('near',20,-100)
await fire('cracker',20,-100); await run(4); await steps(2,0.001); await run(8); await view('near',20,-100); await view('close',20,-100); await pair('d0','d1'); await view('side',20,-100); await view('rim',20,-100)
await view('over',20,-100); await fire('asteroid',24,-96); await run(7); await view('near',20,-100); await view('close',22,-98); await pair('d2','d3')
await view('close',22,-98)
await ef("__ef.here().Lava.U.uLvN.value=0"); await shot('d3')
import json
g=await ef("(()=>{const w=__ef.here(),o={},out=[];for(let la=44;la>=0;la-=.5){const row=[];for(let lo=-122;lo<=-74;lo+=.5){const d=("+D+")(la,lo);w.Deform.sample(d.x,d.y,d.z,o);row.push([Math.round(o.cut),+o.burn.toFixed(2),+o.rim.toFixed(1)])}out.push(row)}return JSON.stringify(out)})()")
open('/tmp/field.json','w').write(g)