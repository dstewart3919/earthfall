import asyncio,sys
T="(()=>{const g=__ef.renderer.getContext(),p=new Uint8Array(4);let b=1e9;for(let i=0;i<3;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);b=Math.min(b,performance.now()-t)}return Math.round(b)})()"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def die(i,nm,dist=3.4,yaw=None):
    W=f"__ef.WORLDS[{i}]"; await ef(f"{W}.raise()"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({W})"); await steps(3); await ef(f"{W}.end.orbit.dist=6371*{dist}")
    if yaw is not None: await ef(f"{W}.end.orbit.yaw={yaw}")
    await steps(4); await ef(f"{W}.state.integ=.0004"); await ef(f"{W}.end.impactAt({W}.eye.clone().normalize(),300,1)"); marks=[(.35,'a'),(.99,'b')]; end=0
    for k in range(700):
        await steps(2,1/30); await asyncio.sleep(.02); c=await ef(f"{W}.state.crack"); ph=await ef(f"{W}.state.phase")
        if k==55: await shot(nm+'0')
        if marks and c>marks[0][0] and ph!='gone':
            m=marks.pop(0); 
            if m[1]=='b': await steps(75,1/30)
            await shot(nm+m[1]); print(nm,m[1],await ef(T),'ms')
        if ph=='gone': break
    for t,n in ((.8,'c'),(3.2,'d'),(8,'e'),(14,'f')):
        for j in range(int((t-end)*3)): await steps(10,1/30); await asyncio.sleep(.03)
        end=t; await shot(nm+n); print(nm,n,await ef(T),'ms')
await die(1,'v',3.0,0.4)
