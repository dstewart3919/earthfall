# how long a frame takes while a weapon is firing. OLD=1: the look up to v89
import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
if os.environ.get('OLD'):
    await ef("localStorage.setItem('space-engine-strike','old')"); await pg.reload(); await pg.wait_for_function("window.__ef&&window.__ef.warm",timeout=120000)
await strike(0); await ef("__ef.warm.then(()=>1)")
T="""(async()=>{const g=__ef.renderer.getContext(),px=new Uint8Array(4),D=[];for(let i=0;i<13;i++){__ef.step(1,1/30);const a=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);D.push(performance.now()-a);await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[6])})()"""
o={}
for w in ['laser','mega','arc','ion','cracker']:
    await rebuild(); await view('over',20,-100); await pick(w)
    if w in HOLDS: await pg.mouse.move(195,422); await pg.mouse.down(); await steps(20,1/30); o[w]=await ef(T); await pg.mouse.up(); await steps(1,1/30)
    else: await fire(w,20,-100); await steps(45,1/30); o[w]=await ef(T)
    await shot(('o' if os.environ.get('OLD') else 'n')+'c_'+w)
print(o)
