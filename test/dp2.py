exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def go(n): i=await ef(f"__ef.WORLDS.findIndex(w=>w.name=='{n}')"); await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)"); await steps(6,1/30)
await go('pulsar'); await r('p0'); await ef("(()=>{const S=__ef.Ship,w=S.at;S.pos.copy(w.C).add(new __ef.V3(0.3,0.5,0.2).multiplyScalar(w.deepR));S.snapCamera()})()"); await steps(4,1/30); await r('p1')
