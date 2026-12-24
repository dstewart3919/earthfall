async def r(n):
    for i in range(5): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(100)
    await shot(n)
await ef("__ef.raise(1)"); await ef("__ef.warm||0"); await steps(3)
await ef("__ef.face(__ef.sunPos)"); await steps(3); await r('e0')
t=await ef("(()=>{const a=performance.now();__ef.timeTo('eclipse');return performance.now()-a})()"); print('search ms',t)
await steps(151,1/30)
info="JSON.stringify([new Date(__ef.Clock.jd*864e5-2440587.5*864e5).toISOString(),__ef.Clock.rate|0,__ef.share(__ef.WORLDS[0],__ef.eye).toFixed(3),__ef.WORLDS[1].C.length()|0,__ef.Clock.nod])"
print(await ef(info)); await r('e1')
T=0;done=0
for i in range(200):
    await steps(6,1/30); T+=.2; s=await ef("__ef.share(__ef.WORLDS[0],__ef.eye)")
    if s<.5 and done==0: await r('e2'); done=1; print('half',T)
    if s<.002 and done==1: await steps(20,1/30); await r('e3'); done=2; print('total',T,await ef(info))
    if s>.01 and done==2: print('end',T); done=3; break
await ef("__ef.setMode('strike')"); await steps(3); await ef("__ef.Clock.show=false;__ef.Clock.rate=0"); await r('e4'); 
