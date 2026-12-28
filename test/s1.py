exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
print(await ef("__ef.WORLDS.map((w,i)=>i+':'+w.name).join(' ')"))
S=await ef("__ef.WORLDS.findIndex(w=>w.name=='sun')")
await steps(3); await ef("__ef.setMode('strike')"); await ef(f"__ef.look(__ef.WORLDS[{S}])"); await steps(20)
ws=await ef("[...document.querySelectorAll('#wrow [data-w]')].filter(b=>b.offsetParent!==null&&getComputedStyle(b).display!='none').map(b=>b.dataset.w)"); print(ws)
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await r('u0')
k=1
import os
ws=os.environ.get('WS','').split(',') if os.environ.get('WS') else ws
for w in ws:
    if w in ('throwstar',): continue
    await pick(w)
    if w in HOLDS: await hold(3,dx=40,dy=15)
    else: await tap()
    await run(4); await r(f'u{k}'); await run(7); await r(f'u{k}b'); print(w, await ef("JSON.stringify([__ef.here().state.phase,+__ef.here().state.integ.toFixed(3)])")); k+=1
    await ef("__ef.here().end.rebuild()"); await steps(30,1/30)
print('n',k)
