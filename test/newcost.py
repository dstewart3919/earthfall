# The surface work since v108, timed: page and worker by function while flying, then every draw call, then each material of the world.
# On the build with timers: BENCH=1 SEED=7 ONLY=sea,alps OUT=name python3 -u test/run.py newcost     (N frames, saves shots/new_<name>.json)
import os, json
N=int(os.environ.get('N','5')); ONLY=[x for x in os.environ.get('ONLY','').split(',') if x]; ALL={}
# name: world, lat, lon (V0: beside a volcano), km up, km/s, dip, bearing
S={'sea':('earth',27,-79,.02,.16,.02,70),'seahigh':('earth',20,-62,20,1.5,.35,70),'surf':('earth',-34.0,18.35,.12,.15,.15,100),'under':('earth',27,-79,-.03,.05,-.05,70),
 'alps':('earth',46.4,8.0,4.5,.5,.2,60),'fields':('earth',48.5,2.0,.5,.3,.15,60),'river':('earth',-3.3,-60.2,.6,.3,.25,280),'etna':('earth',37.62,14.98,4.2,.25,.1,5),
 'land60':('earth',45,8,60,3,.6,30),'orbit':('earth',20,-10,900,6,.9,60),'mars':('mars',-13,40,.4,.4,.2,90),'mars60':('mars',18,40,80,3,.7,90),'moon':('moon',-20,30,1,.4,.25,90),
 'venus':('venus','V0',5,1.5,.3,.2,0),'exo':('exo','V0',7,1.2,.3,.2,0)}
await steps(3); await ef("__ef.warm.then(()=>1)"); LOAD=json.loads(await ef("JSON.stringify(__T.end())")); await ef(open('test/_timing.js').read()); await ef("__T.tune()")
AB=open('test/_ab.js').read().replace('traverseVisible(o=>','traverseVisible(o=>'); CUT=json.load(open(os.environ['CUT'])) if os.environ.get('CUT') else None
WK=[]
for w in pg.workers:
    try: await w.evaluate("__T.tune()"); WK.append(w)
    except Exception as e: print('no watch in',w.url[-30:])
if not ONLY or 'load' in ONLY:
    ALL['load']={'work':LOAD['functions'],'ms':LOAD['ms']}
    print('load ms',round(LOAD['ms']))
    for f in sorted(LOAD['functions'],key=lambda f:-f['own'])[:12]: print(f"{f['own']:8.0f} own {f['all']:8.0f} whole {f['most']:7.0f} worst {f['calls']:8.0f}  {f['name'][:70]}")
PARTS="""(()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,px=new Float32Array(4);__ef.render();const T=(s,n)=>{const D=[];for(let i=0;i<n;i++){r.setRenderTarget(P.scene);r.clear();g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);const a=performance.now();r.render(s,__ef.camera);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);D.push(performance.now()-a)}return D.sort((a,b)=>a-b)[n>>1]};
const M=new Map();__ef.world.traverseVisible(m=>{if((m.isMesh||m.isPoints||m.isLine)&&m.material){const k=m.material;M.has(k)||M.set(k,[]);M.get(k).push(m)}});const all=T(__ef.world,5),L=[];for(const [k,ms] of M){const q=ms.map(m=>m.visible);ms.forEach(m=>m.visible=false);const t=T(__ef.world,3);ms.forEach((m,i)=>m.visible=q[i]);if(all-t>3)L.push([k.name||(k.fragmentShader||k.type).match(/void (?!main|sampleS)(\\w+)/)?.[1]||'?',+(all-t).toFixed(0),ms.length,(k.fragmentShader||'').length])}return JSON.stringify([+all.toFixed(0),L.sort((a,b)=>b[1]-a[1]).slice(0,7)])})()"""
for n,(w,la,lo,h,v,dip,az) in S.items():
    if ONLY and n not in ONLY: continue
    if w=='exo': await ef("__ef.visit('TRAPPIST-1','rock')"); await steps(2)
    else: await ef(f"(async()=>{{await __ef.raise(__ef.WORLDS.findIndex(w=>w.name==='{w}'));return 1}})()"); await steps(2)
    if la=='V0':
        q=json.loads(await ef(f"(()=>{{const v=__ef.WORLDS.find(w=>w.name==='{w}').ground.volc.list[0];return JSON.stringify([v.la,v.lo,v.top])}})()")); la=q[0]-lo/111; lo=q[1]; h+=q[2]
    # the sun 40 degrees up in the east
    await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{w}'),V=__ef.V3,a={la}/57.3,o={lo}/57.3,u=new V(Math.cos(a)*Math.cos(o),Math.cos(a)*Math.sin(o),Math.sin(a)),e=new V(-Math.sin(o),Math.cos(o),0),d=u.multiplyScalar(.64).addScaledVector(e,.77).normalize();
      if(W.first){{const s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-45)%360)+360)%360)/360}}else W.aimSun=()=>W.sun.copy(d);
      __ef.place({la},{lo},{max(h,.02)},W);const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;{f"S.pos.sub(W.C).setLength(W.R+({h})*W.s).add(W.C);" if n in ('etna','venus','under') else ''}
      const p=S.pos.clone().sub(W.C).normalize(),N=W.outw?W.outw(new V(0,0,1)):new V(0,0,1),E=N.clone().cross(p).normalize(),no=p.clone().cross(E),b={az}/57.3,f=no.multiplyScalar(Math.cos(b)).addScaledVector(E,Math.sin(b)).addScaledVector(p,{-dip}).normalize();window.__f=f;__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.snapCamera();return 1}})()""")
    await steps(40,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(3,1/30)
    if CUT:  # what each piece of a shader costs: drawn with and without it, in turns (CUT=file: {scene: [[name, [old, new], ...], ...]})
        out=[]; await ef('(__ef.render(),1)')
        for q in CUT.get(n,[])+CUT.get('*'+('earth' if w=='earth' else 'dry'),[]):
            try: r=await ef(f"{AB}({json.dumps(q[1:])},{os.environ.get('K','9')})"); out.append((r[1]*(1-r[3]),q[0],r[1],r[-1]))
            except Exception as e: print('   ',q[0],str(e)[:90].split(chr(10))[0])
        print(f"\n== {n}",*(f"\n   {ms:6.1f} ms of {all_:5.0f}   {nm}   ({px}% of pixels)" for ms,nm,all_,px in sorted(out,reverse=True))); ALL[n]=out; continue
    # flying: script time only
    for k in WK: await k.evaluate("__T.begin()")
    await ef("__T.begin()")
    fly=f"(()=>{{const S=__ef.Ship;for(let i=0;i<10;i++){{S.landed=false;S.speed={v};S.throttle=1;S.pos.addScaledVector(__f,{v}/30);__ef.step(1,1/30)}}return 1}})()"
    for k in range(9): await ef(fly); await ef("new Promise(r=>setTimeout(()=>r(1),120))")
    F=json.loads(await ef("JSON.stringify(__T.end())")); W_=[]
    for k in WK: W_+=[dict(f,name='WORKER '+f['name']) for f in json.loads(await k.evaluate("JSON.stringify(__T.end())"))['functions']]
    await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(4,1/30); await ef("(__ef.settle(),1)")
    await ef("__bench(1,1/60)"); r=json.loads(await ef(f"__bench({N},1/60)")); P=[f for f in r['functions'] if f['name'].startswith('picture <-')]
    M=json.loads(await ef(PARTS)); await shot('new_'+n)
    ALL[n]={'work':F['functions'],'worker':W_,'pic':P,'mats':M}
    print(f"\n== {n}: picture {sum(f['own'] for f in P)/N:.0f} ms a frame, page script {sum(f['own'] for f in F['functions'])/90:.1f} ms a step, worker {sum(f['own'] for f in W_):.0f} ms for 3 s of flight; alt",await ef("+__ef.Ship.alt.toFixed(2)"))
    print('  pic ',', '.join(f"{f['name'][11:]} {f['own']/N:.0f}" for f in sorted(P,key=lambda f:-f['own'])[:9]))
    print('  mats',M[0],', '.join(f"{a} {b}ms x{c}" for a,b,c,d in M[1]))
    for f in sorted(F['functions'],key=lambda f:-f['own'])[:6]: print(f"  page {f['own']/90:6.2f} a step, worst {f['most']:6.1f}, {f['calls']/90:7.1f} calls  {f['name'][:60]}")
    for f in sorted(W_,key=lambda f:-f['own'])[:5]: print(f"  work {f['own']:6.0f} ms, {f['calls']:8.0f} calls  {f['name'][7:67]}")
json.dump(ALL,open(f"shots/new_{os.environ.get('OUT','x')}.json",'w'))
