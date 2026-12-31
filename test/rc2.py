# Everything that is not the ground, the sea or the plain flight picture, timed: stars, giants, rings, belt, deep places, the map, the jump, weapons, the end of a world.
#   BENCH=1 SEED=7 ONLY=wreck,sunlow OUT=name python3 -u test/run.py restcost      (saves shots/rest_<name>.json, a picture of each: rc_*)
import os, json
N=int(os.environ.get('N','4')); ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]; ALL={}
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef(open('test/_timing.js').read()); await ef("__T.tune()")
src=open('test/newcost.py').read(); i=src.index('PARTS="""')+9; PARTS=src[i:src.index('"""',i)]
want=lambda *n: not ONLY or any(x in ONLY for x in n)
NAMES=json.loads(await ef("JSON.stringify(__ef.WORLDS.map(w=>w.name+(w.star?'*':'')+(w.deep?'!'+w.deep:'')))"))
if not ONLY: print(NAMES)
idx=lambda q: next(i for i,n in enumerate(NAMES) if q in n)
BUSY={}
async def run(n,dt=1/30):   # steps on, script only: what each function takes and its worst single call
    F=json.loads(await ef(f"(()=>{{const L=[];__T.begin();for(let i=0;i<{n};i++){{const t=performance.now();__ef.step(1,{dt});L.push(performance.now()-t)}}const r=__T.end();r.steps=L;return JSON.stringify(r)}})()"))
    for f in F['functions']:
        b=BUSY.setdefault(f['name'],[0,0,0,0]); b[0]+=f['own']; b[1]+=f['calls']; b[2]=max(b[2],f['most']); b[3]=max(b[3],f['all'])
    return F
AB=open('test/_ab.js').read(); CUT=json.load(open(os.environ['CUT'])) if os.environ.get('CUT') else None
async def scene(name,parts=True):
    if CUT and name in CUT and (not ONLY or name in ONLY):
        out=[]; await ef('(__ef.render(),1)')
        for q in CUT[name]:
            try: r=await ef(f"{AB}({json.dumps(q[1:])},{os.environ.get('K','9')})"); out.append((r[1]*(1-r[3]),q[0],r[1],r[-1]))
            except Exception as e: print('   ',q[0],str(e)[:90].split(chr(10))[0])
        print(f"\n== {name}",*(f"\n   {ms:6.1f} ms of {a:5.0f}   {nm}   ({px}% of pixels)" for ms,nm,a,px in sorted(out,reverse=True))); return
    if ONLY and name not in ONLY: BUSY.clear(); return
    F=await run(20); st=sorted(F['steps'])
    await ef("__bench(1,1/60)"); r=json.loads(await ef(f"__bench({N},1/60)")); P=[f for f in r['functions'] if f['name'].startswith('picture <-')]; W=F['functions']
    M=json.loads(await ef(PARTS)) if parts else None; await shot('rc_'+name); ALL[name]={'pic':P,'work':W,'mats':M}
    print(f"\n== {name}: picture {sum(f['own'] for f in P)/N:.0f} ms, script {st[10]:.1f} ms a step (worst {st[-1]:.0f})")
    print('  pic ',', '.join(f"{f['name'][11:]} {f['own']/N:.0f}" for f in sorted(P,key=lambda f:-f['own'])[:8]))
    if M: print('  mats',M[0],', '.join(f"{a} {b} x{c}" for a,b,c,d in M[1]))
    for f in sorted(W,key=lambda f:-f['own'])[:6]:
        if f['own']/20>.25: print(f"  script {f['own']/20:6.2f} a step, worst {f['most']:6.1f}, {f['calls']/20:8.1f} calls  {f['name'][:64]}")
    B=sorted(((v[2],k,v[1]) for k,v in BUSY.items() if v[2]>25),reverse=True)[:6]
    if B: print('  spikes on the way:',', '.join(f"{a:.0f} ms {k[:44]}" for a,k,c in B))
    BUSY.clear()
async def at(i,h,look="W.C",la=8,day=30):
    await ef(f"(async()=>{{await __ef.raise({i});return 1}})()"); await steps(2)
    await ef(f"(()=>{{const W=__ef.WORLDS[{i}],s=W.sun?Math.atan2(W.sun.y,W.sun.x)*57.3:0;__ef.setMode('flight');__ef.place({la},s-{day},{h},W);const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();return 1}})()"); await steps(12,1/30); await ef("(__ef.settle&&__ef.settle(),1)")
SUN=idx('*')
if want('sunlow'): await at(SUN,900); await run(30); await scene('sunlow')
if want('sunmid'): await at(SUN,7000); await run(30); await scene('sunmid')
if want('sunfar'): await at(SUN,300000); await run(20); await scene('sunfar')
if want('jupiter'): await at(idx('jupiter'),60); await run(20); await scene('jupiter')
if want('saturn'): await at(idx('saturn'),90000,la=14); await run(10); await scene('saturn')
async def jump(i,name,*pre):
    if not want(name): return
    await ef(f"__ef.go('jump',__ef.WORLDS[{i}])"); tun=False
    for k in range(80):
        await run(12)
        if 'tunnel' in pre and not tun and await ef("__ef.Jump.on&&__ef.Jump.k!==undefined||!!__ef.Jump.on"): tun=True; await run(150); await scene('tunnel',False)
        if not await ef("__ef.Jump.on||!!__ef.Jump.wait"): break
    await run(40); await scene(name)
for k in ('hole','pillars','wreck','disc'):
    q=[i for i,n in enumerate(NAMES) if '!'+k in n]
    if q: await jump(q[0],{'hole':'hole','pillars':'pillars','wreck':'pulsar','disc':'disc'}[k])
if want('tunnel'): await ef("(__ef.place(10,20,3000),__ef.Ship.landed=false,1)"); await steps(3); ONLY_=ONLY; ONLY=ONLY+['_t'] if ONLY else ONLY; await jump(idx('mars'),'tunnel','tunnel'); ONLY=ONLY_
if want('map','galaxy'):
    await ef("__ef.setMode('flight')"); await ef("__ef.openMap()")
    for nm,s in (('map',9.45),('galaxy',18.0)):
        if not want(nm): continue
        await ef(f"(__ef.Galaxy.Map.to={s},__ef.Galaxy.Map.hand=true,1)")
        for i in range(60): await ef("__ef.mapFrame(0.1)")
        r=json.loads(await ef("(()=>{const g=__ef.renderer.getContext(),p=new Uint8Array(4),L=[];__T.begin();for(let i=0;i<8;i++){const a=performance.now();__ef.mapFrame(.03);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p);L.push(performance.now()-a)}const r=__T.end();r.L=L;return JSON.stringify(r)})()"))
        ALL[nm]=r; print(f"\n== {nm}: {sorted(r['L'])[4]:.0f} ms a frame:",', '.join(f"{f['name'][:40]} {f['own']/8:.1f}" for f in sorted(r['functions'],key=lambda f:-f['own'])[:8]))
D="(__ef.WORLDS[0])"
if want('beam','hits','burning','cracks','wreck','wreck2'):
    await ef("(async()=>{await __ef.raise(0);__ef.landfall(__ef.WORLDS[0],null);__ef.setMode('strike');return 1})()"); await run(20)
    if want('beam'):
        for i in range(40):
            await ef(f"(()=>{{const W=__ef.WORLDS[0],u=W.eye.clone().normalize();u.x+={i}*.004;u.normalize();__ef.Destroy.Weapons.laser(u,1/30,__ef.camera,'mega');return 1}})()"); await run(1)
        await scene('beam'); await ef("(__ef.Destroy.Weapons.laser(null),1)")
    await ef("(__ef.fire('asteroid'),1)"); await run(75); await ef("__ef.settle()"); print(await ef("(()=>{const W=__ef.WORLDS[0];return JSON.stringify([W.state.phase,W.state.t,W.Lava.wins.map(w=>[w.ready,w.row,w.ver,w.last,w.laidT,w.acc,w.out,w.epoch,w.want]),W.Deform.version,W.ground.Jobs.on,W.ground.Jobs.busy,W.ground.Jobs.stats])})()")); await scene('hits')
if want('burning','cracks','wreck','wreck2'):
    await ef("(__ef.here().state.integ=0.002,__ef.fire('asteroid'),1)")
    for k in range(60):
        await run(5)
        if await ef("__ef.here().state.phase")!='alive': break
    await run(75); await scene('burning'); await run(120); await scene('cracks')
    for k in range(80):
        await run(5)
        if await ef("__ef.here().state.phase")=='gone': break
    await run(20); await scene('wreck'); await run(240); await scene('wreck2')
if want('blaster'):
    await ef("(__ef.WORLDS[0].end.rebuild&&__ef.WORLDS[0].end.rebuild(),1)"); await ef("(__ef.setMode('flight'),__ef.place(46.4,8,2.5),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"); await steps(20,1/30)
    await ef("(__ef.Blasters.Blaster.hold(true),1)"); await run(90); await scene('blaster'); await ef("(__ef.Blasters.Blaster.hold(false),1)")
if want('sundie','sunfall'):
    await ef("__ef.setMode('strike')"); await ef(f"__ef.look(__ef.WORLDS[{SUN}])"); await steps(6); await ef("__ef.Star.debug.end()"); await run(600); await scene('sundie'); await run(660); await scene('sunfall')
json.dump(ALL,open(f"shots/rest_{os.environ.get('OUT','x')}.json",'w'))
