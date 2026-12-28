import json, os, statistics
# the page's own work (script time) frame by frame: which frames do much more than the usual one, and what in them
SCN=os.environ.get('SCN','low'); SECS=int(os.environ.get('SECS','60'))
await pg.wait_for_timeout(3000); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(int(os.environ.get('SETTLE','3000')))
if os.environ.get('SHARP')=='0': await ef("(__ef.state.sharp=false,1)")
REC="""(()=>{window.G=[];window.T0=performance.now();let l=T0;const f=()=>{const n=performance.now();G.push([Math.round(n-l),Math.round(n-T0),Math.round(__ef.Ship.alt*10)/10,Math.round(__ef.Ship.speed*100)/100]);l=n;requestAnimationFrame(f)};requestAnimationFrame(f);return 1})()"""
B=os.environ.get('BOOST','false')
if SCN=='takeoff': pre="1"; act="(document.getElementById('bLaunch').click(),__ef.Ship.auto)"
elif SCN=='idle': pre="1"; act="1"
elif SCN=='low': pre="(__ef.place(%s,%s,%s),__ef.Ship.landed=false,__ef.Ship.throttle=1,__ef.Ship.boost=%s,1)"%(os.environ.get('LAT','40.7'),os.environ.get('LON','-74'),os.environ.get('ALT','6'),B); act="(__ef.Ship.throttle=1,1)"
elif SCN=='mars': pre="__ef.raise(2).then(()=>{__ef.landfall(__ef.WORLDS[2],null);__ef.place(-10,-70,%s);__ef.Ship.landed=false;__ef.Ship.throttle=1;__ef.Ship.boost=%s;return 1})"%(os.environ.get('ALT','6'),B); act="(__ef.Ship.throttle=1,1)"
elif SCN=='sun': pre="1"; act="(__ef.go('jump',__ef.WORLDS[10]),1)"
print('pre',await ef(pre)); await pg.wait_for_timeout(int(os.environ.get('PRE','4000')))
cdp=await pg.context.new_cdp_session(pg); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{'interval':500})
await ef(REC); await cdp.send('Profiler.start'); await pg.wait_for_timeout(int(os.environ.get('IDLE','0'))); print('act',await ef(act))
await pg.wait_for_timeout(SECS*1000); G=json.loads(await ef("JSON.stringify(G)")); p=(await cdp.send('Profiler.stop'))['profile']
json.dump(p,open('/tmp/prof.json','w'))
N={n['id']:n for n in p['nodes']}; par={c:n['id'] for n in p['nodes'] for c in n.get('children',[])}
def name(i): f=N[i]['callFrame']; return (f['functionName'] or 'anon')+':'+f['url'].split('/')[-1]+':'+str(f['lineNumber']+1)
def stack(i):
    st=[]
    while i in par: st.append(name(i)); i=par[i]
    return st
SK={}
def own(st):  # the first frame that is the game's own code
    for x in st:
        if 'three.module' not in x and not x.endswith('::0'): return x
    return st[0] if st else '?'
t0=p['startTime']; ts=[]; t=0
for s,dl in zip(p['samples'],p['timeDeltas']):
    t+=dl; st=SK.get(s)
    if st is None: st=SK[s]=stack(s)
    if not st or st[0].startswith('(idle)') or st[0].startswith('(program)'): continue
    ts.append((t/1000,st,dl/1000))
# frames: recorder times are relative to T0; align by the first sample ~ recorder start (close enough: both started together)
fr=[]; i=0
for g in G:
    a=g[1]-g[0]; b=g[1]; js=0; agg={}
    while i<len(ts) and ts[i][0]<=b:
        if ts[i][0]>a: js+=ts[i][2]; k=own(ts[i][1]); agg[k]=agg.get(k,0)+ts[i][2]
        i+=1
    fr.append((js,g,agg))
J=[f[0] for f in fr]; med=statistics.median(J); d=[g[0] for g in G]
print(SCN,'frames',len(G),'frame ms median',statistics.median(d),'| script ms per frame: median',round(med,1),'p90',round(sorted(J)[int(len(J)*.9)],1),'max',round(max(J),1),'| end alt',G[-1][2],'speed',G[-1][3])
tot={}
for js,g,agg in fr:
    for k,v in agg.items(): tot[k]=tot.get(k,0)+v
print('whole run, by the game function that asked for it (ms):'); [print('   ',round(v),k) for k,v in sorted(tot.items(),key=lambda x:-x[1])[:int(os.environ.get('TOP','14'))]]
big=sorted([f for f in fr if f[0]>med*2+8],key=lambda f:-f[0]); print('frames with over twice the usual script work:',len(big),'of',len(fr))
for js,g,agg in sorted(big[:int(os.environ.get('SHOW','14'))],key=lambda f:f[1][1]):
    print(f"t={g[1]/1000:.1f} script={js:.0f}ms frame={g[0]} alt={g[2]} v={g[3]}  "+' | '.join(f"{round(v)} {k}" for k,v in sorted(agg.items(),key=lambda x:-x[1])[:4]))
print('moon', await ef("JSON.stringify(__ef.WORLDS[1].ground?[__ef.WORLDS[1].awake,__ef.WORLDS[1].ground.stats,__ef.WORLDS[1].eye.length()]:null)"))
print('info', await ef("JSON.stringify([__ef.Sharp&&__ef.Sharp.info,__ef.here().name])"))
