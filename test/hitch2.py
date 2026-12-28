import json, os, statistics
# what the page asked the graphics card to do, frame by frame: uploads (in megapixels / MB), new shaders, first uses, read-backs. Counted, not timed: the test machine has no graphics card
SCN=os.environ.get('SCN','low'); SECS=int(os.environ.get('SECS','60'))
await pg.wait_for_timeout(3000); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(int(os.environ.get('SETTLE','3000')))
if os.environ.get('WAITPRIME'):
    for i in range(140):
        if await ef("[5,2,4,6,3].every(i=>__ef.WORLDS[i].warmed)&&!!__ef.WORLDS[1].ground"): break
        await pg.wait_for_timeout(4000)
    print('primed after',i*4,'s'); await pg.wait_for_timeout(15000)
if os.environ.get('SHARP')=='0': await ef("(__ef.state.sharp=false,1)")
REC=r"""(()=>{window.G=[];window.T0=performance.now();let l=T0;const r=__ef.renderer,gl=r.getContext();window.F={tex:0,buf:0,link:0,first:0,read:0,mip:0,why:[]};
const who=()=>{const s=(new Error().stack||'').split('\n').slice(3).map(x=>x.trim().replace(/^at /,'').replace(/\(?https?:\/\/[^)]*\/([^/:)]+):(\d+):\d+\)?/,'$1:$2')).filter(x=>!/three\.module|computed/.test(x));return s.slice(0,5).join(' < ')};
const wrap=(k,fn)=>{const o=gl[k].bind(gl);gl[k]=function(){fn.apply(null,arguments);return o.apply(null,arguments)}};
const px=(a,sub)=>{let w,h;if(sub){if(a.length>=9){w=a[4];h=a[5]}else{const s=a[6];w=s.width||s.videoWidth||0;h=s.height||s.videoHeight||0}}else{if(a.length>=9){w=a[3];h=a[4]}else{const s=a[5];w=s.width||0;h=s.height||0}}return w*h/1e6};
wrap('texImage2D',function(){const m=px(arguments,false);F.tex+=m;if(m>0.5)F.why.push('texImage '+m.toFixed(1)+'MP '+who())});
wrap('texSubImage2D',function(){const m=px(arguments,true),a=arguments,src=a[a.length-1];F.tex+=m;if(m>0.2)F.why.push('texSub '+m.toFixed(2)+'MP '+(a.length>=9?a[4]+'x'+a[5]:src.width+'x'+src.height)+' '+(src&&src.constructor?src.constructor.name:'')+' '+who())});
wrap('texStorage2D',function(t,lv,f,w,h){const m=w*h/1e6;if(m>0.2)F.why.push('texStorage '+w+'x'+h+' levels '+lv+' fmt 0x'+f.toString(16)+' '+who())});
wrap('texImage3D',function(t,lv,f,w,h,d){const m=w*h*d/1e6;F.tex+=m;if(m>0.5)F.why.push('tex3D '+m.toFixed(1)+'MP '+who())});
wrap('texSubImage3D',function(t,lv,x,y,z,w,h,d){const m=w*h*d/1e6;F.tex+=m;if(m>0.5)F.why.push('texSub3D '+m.toFixed(1)+'MP '+who())});
wrap('generateMipmap',function(){F.mip++;});
wrap('bufferData',function(t,d){const b=(d&&d.byteLength||d||0)/1e6;F.buf+=b;if(b>0.4)F.why.push('buffer '+b.toFixed(2)+'MB '+who())});
wrap('bufferSubData',function(t,o,d){const b=(d&&d.byteLength||0)/1e6;F.buf+=b;if(b>0.4)F.why.push('bufferSub '+b.toFixed(2)+'MB '+who())});
wrap('linkProgram',function(p){F.link++;let sig='';try{for(const sh of gl.getAttachedShaders(p)){if(gl.getShaderParameter(sh,gl.FRAGMENT_SHADER?gl.SHADER_TYPE:0)!==gl.FRAGMENT_SHADER)continue;const src=gl.getShaderSource(sh)||'',nm=(src.match(/SHADER_NAME (\S*)/)||[])[1]||'',ty=(src.match(/SHADER_TYPE (\S*)/)||[])[1]||'',i=src.lastIndexOf('void main');sig=ty+' '+nm+' len'+src.length+' '+src.slice(i+11,i+120).replace(/\s+/g,' ')}}catch(e){sig='?'+e}F.why.push('link '+sig)});
wrap('readPixels',function(){F.read++;F.why.push('readPixels '+who())});
wrap('getActiveUniform',function(){F.first++;});
const f=()=>{const n=performance.now();G.push([Math.round(n-l),Math.round(n-T0),+F.tex.toFixed(2),+F.buf.toFixed(2),F.link,F.first,F.read,F.mip,F.why.slice(0,6),Math.round(__ef.Ship.alt*10)/10+' '+__ef.here().name+(__ef.Jump.on?' JUMP':'')+(__ef.Jump.wait?' WAIT':''),r.info.memory.textures,r.info.memory.geometries,r.info.programs.length]);window.F={tex:0,buf:0,link:0,first:0,read:0,mip:0,why:[]};l=n;requestAnimationFrame(f)};requestAnimationFrame(f);return 1})()"""
if SCN=='takeoff': pre="1"; act="(document.getElementById('bLaunch').click(),__ef.Ship.auto)"
elif SCN=='low': pre="(__ef.place(40.7,-74,%s),__ef.Ship.landed=false,__ef.Ship.throttle=0.9,1)"%os.environ.get('ALT','6'); act="(__ef.Ship.throttle=0.9,1)"
elif SCN=='mars': pre="__ef.raise(2).then(()=>{__ef.landfall(__ef.WORLDS[2],null);__ef.place(-10,-70,6);__ef.Ship.landed=false;__ef.Ship.throttle=0.9;return 1})"; act="(__ef.Ship.throttle=0.9,1)"
elif SCN=='jump': pre="(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"; act="(__ef.go('jump',__ef.WORLDS[%s]),1)"%os.environ.get('TO','5')
elif SCN=='sun': pre="(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"; act="(__ef.go('jump',__ef.WORLDS[10]),1)"
print('pre',await ef(pre)); await pg.wait_for_timeout(int(os.environ.get('PRE','4000')))
await ef(REC); await pg.wait_for_timeout(int(os.environ.get('IDLE','0'))); print('act',await ef(act))
await pg.wait_for_timeout(SECS*1000); G=json.loads(await ef("JSON.stringify(G)"))
d=[g[0] for g in G]; med=statistics.median(d); print(SCN,'frames',len(d),'median',med,'p90',sorted(d)[int(len(d)*.9)],'max',max(d))
A=[g for g in G if g[1]>int(os.environ.get('IDLE','0'))+int(os.environ.get('AFTER','3000'))]
if A:
    da=sorted(g[0] for g in A); ma=statistics.median(da); print('AFTER the action (+3 s): frames',len(A),'median',ma,'p99',da[int(len(da)*.99)],'max',da[-1],'| over 2x median:',sum(1 for x in da if x>2*ma),'| over 3x:',sum(1 for x in da if x>3*ma),'| shaders built',sum(g[4] for g in A),'| first uses',sum(1 for g in A if g[5]>20),'| MP sent',round(sum(g[2] for g in A),1))
last=None
for g in G:
    st=str(g[9]).split(' ',1)[1]
    if st!=last: print(f'   at t={g[1]/1000:.1f}s: {st}'); last=st
for tag in ('WAIT','JUMP'):
    X=[g for g in G if tag in str(g[9])]
    if X: print('   while',tag,': frames',len(X),'max',max(g[0] for g in X),'shaders built',sum(g[4] for g in X),'MP sent',round(sum(g[2] for g in X),1))
arr=[g for g in G if 'JUMP' in str(g[9])]
if arr:
    t1=arr[-1][1]; X=[g for g in G if g[1]>t1]
    if X: dx=sorted(g[0] for g in X); mx=statistics.median(dx); print('   after arriving: frames',len(X),'median',mx,'max',dx[-1],'over 2x median',sum(1 for x in dx if x>2*mx),'shaders built',sum(g[4] for g in X),'first uses',sum(1 for g in X if g[5]>20),'MP sent',round(sum(g[2] for g in X),1))
print('totals: tex MP',round(sum(g[2] for g in G),1),'buf MB',round(sum(g[3] for g in G),1),'links',sum(g[4] for g in G),'uniform reads',sum(g[5] for g in G),'readPixels',sum(g[6] for g in G),'mips',sum(g[7] for g in G))
print('end: alt',G[-1][9],'textures',G[0][10],'->',G[-1][10],'geoms',G[0][11],'->',G[-1][11],'progs',G[0][12],'->',G[-1][12])
ev=[g for g in G if g[2]>0.3 or g[3]>0.3 or g[4] or g[5]>20 or g[0]>med*1.6+60]
print('frames with work or slow:',len(ev))
for g in ev[:int(os.environ.get('SHOW','45'))]:
    print(f"t={g[1]/1000:.1f} dur={g[0]} tex={g[2]}MP buf={g[3]}MB link={g[4]} uni={g[5]} read={g[6]} mip={g[7]} alt={g[9]}")
    seen={}
    for w in g[8]: seen[w]=seen.get(w,0)+1
    for w,c in seen.items():
        if not w.startswith('readPixels Object.ask gpuread'): print('     ',c,'x',w[:230])
print('info', await ef("JSON.stringify([__ef.Sharp&&__ef.Sharp.info,__ef.mapInfo,__ef.here().name,__ef.Ship.alt,__ef.Ship.speed])"))
