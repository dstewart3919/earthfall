# Where the time goes, function by function. Needs the build with timers:
#   BENCH=1 ESBUILD=... ACORN=... node tools/pack.mjs        then        BENCH=1 SEED=7 python3 -u test/run.py bench
# ONLY=orbit,hits picks scenes, N frames each, TOP lines a list, OUT=name saves shots/bench_<name>.json, VS=name compares with one saved.
# 'work' is script time. 'picture' is each draw call of the renderer waited for to its end, named after the function that asked for it.
import os, json
N=int(os.environ.get('N','10')); TOP=int(os.environ.get('TOP','14')); ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]; ALL={}
VS=json.load(open(f"shots/bench_{os.environ['VS']}.json")) if os.environ.get('VS') else None
await steps(3); await ef("__ef.warm.then(()=>1)"); LOAD=json.loads(await ef("JSON.stringify(__T.end())"))
await ef(open('test/_timing.js').read())
print('the stopwatch itself costs',[round(x,2) for x in await ef("__T.tune()")],'microseconds a call (taken off)')
if not ONLY or 'load' in ONLY:
    print(f"\n== load: {LOAD['ms']:.0f} ms from the first code to all built. Script time by function, then what was waited for")
    for f in sorted(LOAD['functions'],key=lambda f:-f['own'])[:TOP]: print(f"{f['own']:9.1f} own {f['all']:9.1f} whole {f['calls']:9.0f} calls  {f['name'][:74]}")
    for f in sorted(LOAD['functions'],key=lambda f:-f['waited'])[:6]: print(f"{f['waited']:9.0f} waited {f['waits']:9.0f} times  {f['name'][:74]}")
SUN=await ef("__ef.WORLDS.findIndex(w=>w.star)")
async def world(i):
    if i: await ef(f"__ef.raise({i})")
    await ef(f"(__ef.landfall(__ef.WORLDS[{i}],null),1)"); await steps(3,1/30)
async def fly(i,la,lo,h): await world(i); await ef(f"(__ef.setMode('flight'),__ef.place({la},{lo},{h},__ef.WORLDS[{i}]),__ef.Ship.landed=false,__ef.Ship.throttle=0.5,1)"); await steps(3,1/60); await ef("__ef.settle()")
async def scene(name,dt=1/30):
    if ONLY and name not in ONLY: return
    await ef(f"__bench(2,{dt})"); r=json.loads(await ef(f"__bench({N},{dt})")); F=r['functions']; ALL[name]=F
    P=[f for f in F if f['name'].startswith('picture <-')]; W=[f for f in F if not f['name'].startswith('picture <-')]
    pic=sum(f['own'] for f in P)/N; work=sum(f['own'] for f in W)/N; old={f['name']:f for f in VS.get(name,[])} if VS else {}
    print(f"\n== {name}: picture {pic:.1f} ms, work {work:.2f} ms a frame, {len(W)} functions, {sum(f['calls'] for f in W)//N} calls")
    for L in (P,W):
        for f in sorted(L,key=lambda f:-f['own'])[:TOP if L is W else 9]:
            o=old.get(f['name']); print(f"{f['own']/N:9.3f} own {f['all']/N:9.3f} whole {f['most']:8.2f} worst {f['calls']/N:8.1f} calls  {f['name'][:74]}"+(f"   was {o['own']/N:.3f}" if o else ''))
want=lambda *n: not ONLY or any(x in ONLY for x in n)
if want('low'): await fly(0,40.7,-74,1); await scene('low')
if want('orbit'): await fly(0,10,-100,900); await scene('orbit')
if want('moon'): await fly(1,5,20,3); await scene('moon')
if want('jupiter'): await fly(5,10,20,3000); await scene('jupiter')
if want('sun'): await world(SUN); await steps(10,1/30); await scene('sun')
if want('hits','burning','cracks','wreck'):
    await world(0); await ef("(__ef.setMode('strike'),1)"); await steps(20,1/30)
    await ef("(__ef.fire('asteroid'),1)"); await steps(75,1/30); await ef("__ef.settle()"); await scene('hits')
if want('burning','cracks','wreck'):
    await ef("(__ef.here().state.integ=0.002,__ef.fire('asteroid'),1)")
    for k in range(60):
        await steps(5,1/30)
        if await ef("__ef.here().state.phase")!='alive': break
    print('phase',await ef("__ef.here().state.phase"))
    await steps(75,1/30); await scene('burning'); await steps(120,1/30); await scene('cracks')
    for k in range(80):
        await steps(5,1/30)
        if await ef("__ef.here().state.phase")=='gone': break
    print('phase',await ef("__ef.here().state.phase")); await steps(20,1/30); await scene('wreck')
if os.environ.get('OUT'): json.dump(ALL,open(f"shots/bench_{os.environ['OUT']}.json",'w'))
