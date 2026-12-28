# The whole trip, timed function by function: every planet, the Moon, Ceres, the comet, the sun and the deep places. At each: low over the
# ground, a climb through the air into space, round to the night side and back, and the jump to the next. Then hits on three worlds.
#   BENCH=1 SEED=7 OUT=before python3 -u test/run.py tour       (with the timed build: tools/pack.mjs, BENCH=1)
#   python3 test/delta.py before after                          (times and pixels, side by side)
# W=0,1,2 picks worlds, N frames each. Writes shots/tour_<OUT>.json and a picture of every stop, taken at a fixed moment with the same random row.
import os, json, math, time
N=int(os.environ.get('N','4')); OUT=os.environ.get('OUT','x'); PICS=not os.environ.get('NOPICS'); JUMPS=not os.environ.get('NOJUMPS')
WS=[int(x) for x in os.environ.get('W','0,1,3,4,2,12,9,5,6,7,8,10,24,11,13,17').split(',')]; F=f"shots/tour_{OUT}.json"
ALL=json.load(open(F)) if os.environ.get('MORE') and os.path.exists(F) else {}
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef(open('test/_timing.js').read()); await ef("__T.tune()")
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("""(()=>{window.__row=()=>{let q=7;Math.random=()=>{q=(q*1664525+1013904223)%4294967296;return q/4294967296}};
// low over a world's day side (or its night side), looking along the ground or a little down
window.__at=(i,h,side,dip,la)=>{const W=__ef.WORLDS[i];let L=0,b=-9;for(let l=-180;l<180;l+=4){__ef.place(la,l,h,W);const u=__ef.Ship.pos.clone().sub(W.C).normalize(),s=(W.first?W.sun.clone():W.outw(W.sun.clone(),new __ef.V3()));const d=-Math.abs(u.dot(s)-side);if(d>b){b=d;L=l}}
 if(i===0&&h<30&&side>0){const G=[[40.7,-74],[47,8],[23,10],[39,-106],[-15,-55],[-25,135],[48,105],[33,-114],[5,20],[28,86]];b=-9;for(const [a,o] of G){__ef.place(a,o,h,W);const d=-Math.abs(__ef.Ship.pos.clone().sub(W.C).normalize().dot(W.sun)-side);if(d>b){b=d;la=a;L=o}}}
 __ef.place(la,L,h,W);const S=__ef.Ship,u=S.pos.clone().sub(W.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,dip).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0.4;S.snapCamera();return L}})()""")
async def stop(name,n=N,dt=1/30):
    await ef("(__row(),__ef.state.t=100,__ef.state.shake=0,1)")
    await ef(f"__bench(2,{dt})")
    if PICS: await ef("(__row(),__ef.state.t=100,1)"); await steps(1,1e-5); await shot(f"t_{OUT}_{name}")
    r=json.loads(await ef(f"__bench({n},{dt})")); ALL[name]=dict(n=n,functions=[f for f in r['functions'] if f['own']>0.004*n or f['name'].startswith('picture <-')])
    P=[f for f in r['functions'] if f['name'].startswith('picture <-')]; pic=sum(f['own'] for f in P)/n; work=sum(f['own'] for f in r['functions'] if f not in P)/n
    ALL[name].update(picture=pic,work=work); json.dump(ALL,open(F,'w'))
    print(f"{name:20s} {pic:7.1f} + {work:5.2f} ms   "+', '.join(f"{f['name'][11:].replace('pass ','')} {f['own']/n:.0f}" for f in sorted(P,key=lambda f:-f['own'])[:7]),flush=True)
info=json.loads(await ef("JSON.stringify(__ef.WORLDS.map(w=>[w.name,!!w.star,!!w.gas,!!w.far]))")); last=None
for i in WS:
    name,star,gas,far=info[i]
    if i: await ef(f"__ef.raise({i})")
    await ef("(__ef.setMode('flight'),1)")
    if JUMPS and last is not None and not far and i in (1,5,10):
        await ef(f"(__ef.place(10,-60,400,__ef.WORLDS[{last}]),__ef.go('jump',__ef.WORLDS[{i}]),1)")
        for k in range(300):
            await steps(1,1/30)
            if k%25==24: await pg.wait_for_timeout(200)
            if await ef("__ef.Jump.phase=='tunnel'&&__ef.Jump.t>1.5"): break
        await stop(name+'-jump')
        for k in range(300):
            await steps(1,1/30)
            if not await ef("__ef.Jump.on"): break
    last=i
    await ef(f"(__ef.landfall(__ef.WORLDS[{i}],null),1)"); await steps(3,1/60)
    if far or star:
        await ef("__ef.settle()"); await stop(name+'-arrive')
        if star:
            for h in (3000,60000): await ef(f"__at({i},{h},0.6,-0.3,8)"); await steps(2,1e-4); await ef("__ef.settle()"); await stop(f"{name}-{h}km")
        continue
    P=[('ground',0.25,0.6,-0.22),('low',2,0.6,-0.12),('high',12,0.6,-0.2),('edge',90,0.6,-0.25),('space',900,0.6,-0.45),('far',9000,0.5,-0.9),('night',300,-0.5,-0.3)]
    if gas: P=[p for p in P if p[0] not in ('ground',)]
    for s,h,side,dip in P:
        await ef(f"__at({i},{h},{side},{dip},{12 if i else 20})"); await steps(1,1e-4); await ef("__ef.settle()"); await steps(1,1e-4); await stop(f"{name}-{s}")
