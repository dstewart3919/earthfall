import json, os, statistics
SCN=os.environ.get('SCN','takeoff'); SECS=int(os.environ.get('SECS','60'))
await pg.wait_for_timeout(3000); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(int(os.environ.get('SETTLE','6000')))
REC="""(()=>{window.G=[];window.T0=performance.now();let l=T0;const r=__ef.renderer,gl=r.getContext(),seen=new Set(r.info.programs.map(p=>p.id));window.GLT={};
for(const k of ['getProgramParameter','getShaderParameter','linkProgram','compileShader','texImage2D','texSubImage2D','texImage3D','texStorage2D','compressedTexSubImage2D','compressedTexImage2D','readPixels','getBufferSubData','clientWaitSync','finish','generateMipmap','copyTexSubImage2D','bufferData','getError','checkFramebufferStatus','getUniformLocation','getActiveUniform','blitFramebuffer','getParameter']){const o=gl[k].bind(gl);gl[k]=function(){const t=performance.now(),v=o.apply(null,arguments),d=performance.now()-t;if(d>3)GLT[k]=(GLT[k]||0)+d;return v}}
const sig=p=>{try{const s=gl.getShaderSource(p.fragmentShader)||'',i=s.lastIndexOf('void main');return (p.name||'')+'|'+s.length+'|'+s.slice(i+10,i+90).replace(/\\s+/g,' ')}catch(e){return 'x'}};
const f=()=>{const n=performance.now(),np=[];for(const p of r.info.programs)if(!seen.has(p.id)){seen.add(p.id);np.push(sig(p))}const t=Object.entries(GLT).filter(e=>e[1]>25).map(e=>e[0]+':'+Math.round(e[1]));window.GLT={};G.push([Math.round(n-l),Math.round(n-T0),r.info.programs.length,r.info.memory.textures,Math.round(__ef.Ship.alt),np,t,__ef.Ship.auto||'',Math.round(__ef.Ship.speed*10)/10]);l=n;requestAnimationFrame(f)};requestAnimationFrame(f);return 1})()"""
cdp=await pg.context.new_cdp_session(pg); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{'interval':2000})
if SCN=='takeoff': pre="1"; act="(document.getElementById('bLaunch').click(),__ef.Ship.auto)"
elif SCN=='low': pre="(__ef.place(40.7,-74,6),__ef.Ship.landed=false,__ef.Ship.throttle=0.7,1)"; act="(__ef.Ship.throttle=0.7,1)"
elif SCN=='mars': pre="__ef.raise(2).then(()=>{__ef.landfall(__ef.WORLDS[2],null);__ef.place(-10,-70,6);__ef.Ship.landed=false;__ef.Ship.throttle=0.7;return 1})"; act="(__ef.Ship.throttle=0.7,1)"
elif SCN=='sun': pre="1"; act="__ef.go('jump',__ef.WORLDS[10])"
await ef(pre); await pg.wait_for_timeout(int(os.environ.get('PRE','8000')))
await cdp.send('Profiler.start'); await ef(REC); await pg.wait_for_timeout(int(os.environ.get('IDLE','0'))); print('act',await ef(act))
await pg.wait_for_timeout(SECS*1000); p=(await cdp.send('Profiler.stop'))['profile']; G=json.loads(await ef("JSON.stringify(G)"))
d=[g[0] for g in G]; med=statistics.median(d); print(SCN,'frames',len(d),'median',med,'p90',sorted(d)[int(len(d)*.9)],'max',max(d))
N={n['id']:n for n in p['nodes']}; par={c:n['id'] for n in p['nodes'] for c in n.get('children',[])}
ts=[]; t=0
for s,dl in zip(p['samples'],p['timeDeltas']): t+=dl; ts.append((t/1000,s,dl/1000))
def name(i): f=N[i]['callFrame']; return (f['functionName'] or 'anon')+':'+f['url'].split('/')[-1]+':'+str(f['lineNumber']+1)
bad=[g for g in G if g[0]>med*1.6+60]; print('slow frames',len(bad),'of',len(G))
for g in bad[:int(os.environ.get('SHOW','14'))]:
    a=g[1]-g[0]; b=g[1]; agg={}
    for (tt,s,dl) in ts:
        if a<tt<=b:
            st=[];i=s
            while i in par: st.append(name(i)); i=par[i]
            if not st or st[0].startswith('(idle)'): continue
            k=' < '.join(x for x in st[:6]); agg[k]=agg.get(k,0)+dl
    top=sorted(agg.items(),key=lambda x:-x[1])[:3]
    print(f"t={g[1]/1000:.1f}s dur={g[0]} progs={g[2]} tex={g[3]} alt={g[4]} auto={g[7]} v={g[8]} gl={g[6]} NEW={[x[:120] for x in g[5]]}"); [print('    ',round(v),k[:200]) for k,v in top if not k.startswith('(program)')][:2]
print('info', await ef("JSON.stringify([__ef.Sharp&&__ef.Sharp.info,__ef.mapInfo,__ef.here().name,__ef.Ship.alt])"))
