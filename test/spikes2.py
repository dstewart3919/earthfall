# steps that hold the game up, script only, on the plain build: the first hit, the cracks, the burst, held blasters. S=hit,blast picks
import os,json
S=os.environ.get('S','hit,blast').split(',')
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),3000))"); await steps(30,1/30)
CDP=await pg.context.new_cdp_session(pg); await CDP.send('Profiler.enable'); await CDP.send('Profiler.setSamplingInterval',{'interval':1000})
def heavy(p,top=14):
    N={n['id']:n for n in p['nodes']}; par={c:n['id'] for n in p['nodes'] for c in n.get('children',[])}; own={}; whole={}
    for s_,d in zip(p['samples'],p['timeDeltas']):
        seen=set(); i=s_; first=True
        while i is not None:
            f=N[i]['callFrame']; k=(f['functionName'] or '?')+':'+str(f['lineNumber'])+':'+str(f['columnNumber'])
            if first: own[k]=own.get(k,0)+d/1000; first=False
            if k not in seen: whole[k]=whole.get(k,0)+d/1000; seen.add(k)
            i=par.get(i)
    print('   own  ',', '.join(f'{k} {v:.0f}' for k,v in sorted(own.items(),key=lambda x:-x[1])[:top] if '(idle)' not in k)); print('   whole',', '.join(f'{k} {v:.0f}' for k,v in sorted(whole.items(),key=lambda x:-x[1])[:26] if '(' not in k))
async def run(n,tag,CDP=CDP):
    if os.environ.get('PROF') and tag in os.environ['PROF'].split(','):
        await CDP.send('Profiler.start'); await run_(n,tag); heavy((await CDP.send('Profiler.stop'))['profile'])
    else: await run_(n,tag)
async def run_(n,tag):
    L=[]
    for k in range(0,n,10):
        L+=json.loads(await ef("(()=>{const g=__ef.renderer.getContext(),L=[];for(let i=0;i<10;i++){const t=performance.now();__ef.step(1,1/30);L.push(performance.now()-t)}return JSON.stringify(L)})()")); await ef("new Promise(r=>setTimeout(()=>r(1),30))")
    q=sorted(L); print(f"{tag:10} middle {q[len(q)//2]:6.1f}  worst five",[round(v) for v in q[-5:]],'at step',L.index(q[-1]))
if 'hit' in S:
    await ef("(__ef.setMode('strike'),1)"); await run(20,'calm'); await ef("(__ef.fire('asteroid'),1)"); await run(80,'hit 1'); await ef("(__ef.fire('asteroid'),1)"); await run(80,'hit 2')
    await ef("(__ef.here().state.integ=0.002,__ef.fire('asteroid'),1)"); await run(160,'burning'); await run(160,'cracks')
    for k in range(20):
        if await ef("__ef.here().state.phase")=='gone': break
        await run(20,'to burst')
    await run(100,'wreck'); await ef("(__ef.WORLDS[0].end.rebuild&&__ef.WORLDS[0].end.rebuild(),1)")
if 'blast' in S:
    await ef("(__ef.setMode('flight'),__ef.place(46.4,8,2.5),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"); await run(40,'hover')
    await ef("(__ef.Blasters.Blaster.hold(true),1)"); await run(20,'fire 1'); await run(100,'fire on'); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await run(40,'after')
