import json
# which shaders the ship's own guns, and low flight, need that forFlight (warm.js) has not built: hold everything else back
await ef("window.__efHold=true"); await steps(3)
await pg.wait_for_timeout(9000); await steps(40); await pg.wait_for_timeout(3000)
async def go(n):
    for i in range(n//6): await ef("(__ef.step(6,1/60),__ef.render(),1)"); await pg.wait_for_timeout(15)
NEW="""(()=>{const R=__ef.renderer;window.HADP=window.HADP||new Set();const out=[];for(const p of R.info.programs)if(!HADP.has(p.id)){HADP.add(p.id);const src=R.getContext().getShaderSource(p.fragmentShader).split('\\n').filter(l=>/^(uniform|varying)/.test(l.trim())&&!/viewMatrix|cameraPosition|isOrtho|toneMapping/.test(l)).slice(0,6).join(' ').slice(0,170);out.push(p.type+' '+src)}return JSON.stringify(out)})()"""
await go(12); print('OLD',len(json.loads(await ef(NEW))))
await ef("(__ef.place(40.9,-74.3,0.4),__ef.Ship.landed=false,__ef.Ship.throttle=0.3,1)"); await go(60)
for x in json.loads(await ef(NEW)): print('FLY',x)
await ef("(__ef.Ship.throttle=1,__ef.Ship.boost=true,1)"); await go(120)
for x in json.loads(await ef(NEW)): print('FAST',x)
await ef("(__ef.Blasters.Blaster.hold(true),1)"); await go(90); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await go(60)
for x in json.loads(await ef(NEW)): print('GUN',x)
await ef("(__ef.fire('meteor'),1)"); await go(300)
for x in json.loads(await ef(NEW)): print('METEOR',x)
await ef("(__ef.place(40.2,-72.5,0.3),1)"); await go(60); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await go(90); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await go(60)
for x in json.loads(await ef(NEW)): print('SEA',x)
