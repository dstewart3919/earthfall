import json, os, statistics
# low, fast flight, one frame at a time: script, drawing (waited for) and what is sent to the graphics card, frame by frame
LAT,LON,ALT=[float(x) for x in os.environ.get('AT','40.7,-74,1.5').split(',')]; N=int(os.environ.get('N','420')); B=os.environ.get('BOOST','true'); HD=os.environ.get('HD','0')
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("""(()=>{const gl=__ef.renderer.getContext();const E=window.EV={};window.EVR=()=>{for(const k in E)delete E[k]};const a=(k,n)=>{E[k]=(E[k]||0)+n};
const size=x=>x==null?0:typeof x==='number'?x:x.byteLength!==undefined?x.byteLength:(x.width||0)*(x.height||0)*4;
const w=(n,f)=>{const o=gl[n].bind(gl);gl[n]=(...p)=>{f(...p);return o(...p)}};
w('bufferData',(t,d)=>{a('newbuf',1);a('bufKB',size(d)/1024)});w('bufferSubData',(t,o,d)=>a('bufKB',size(d)/1024));
w('texSubImage2D',(...p)=>{a('tex2',1);a('texKB',size(p[p.length-1])/1024)});w('texSubImage3D',(...p)=>{a('tex3',1);a('texKB',size(p[p.length-1])/1024)});
w('texImage2D',(...p)=>{a('newtex',1);a('texKB',size(p[p.length-1])/1024)});w('texStorage2D',()=>a('newtex',1));w('texStorage3D',()=>a('newtex',1));w('generateMipmap',()=>a('mips',1));
w('linkProgram',()=>a('link',1));w('createVertexArray',()=>a('vao',1));w('getParameter',()=>a('getParam',1));w('readPixels',()=>a('read',1));w('getBufferSubData',()=>a('getbuf',1));w('drawElements',()=>a('draws',1));w('drawArrays',()=>a('draws',1));return 1})()""")
await ef(f"(__ef.place({LAT},{LON},{ALT}),__ef.Ship.landed=false,__ef.Ship.throttle={os.environ.get("THR","1")},__ef.Ship.boost={B},__ef.Ship.snapCamera(),1)")
await ef("__ef.settle()"); 
for k in range(6): await ef("(__ef.step(5,1/60),__ef.render(),1)"); await pg.wait_for_timeout(200)
one="""new Promise(r=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);EVR();__ef.Ship.boost=%s;const a=performance.now();__ef.step(1,1/60);const b=performance.now();__ef.render();const c=performance.now();const e=JSON.stringify(EV);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const d=performance.now();
const s=__ef.here().ground.stats;setTimeout(()=>r(JSON.stringify([b-a,c-b,d-c,JSON.parse(e),__ef.Ship.alt,__ef.Ship.speed,s.patches,s.building])),%s)})"""%(B,os.environ.get('GAP','8'))
F=[json.loads(await ef(one)) for i in range(N)]
tot=[f[0]+f[1]+f[2] for f in F]; med=statistics.median
print('AT',os.environ.get('AT'),'speed %.2f -> %.2f km/s alt %.2f -> %.2f'%(F[0][5],F[-1][5],F[0][4],F[-1][4]))
for n,i in (('step',0),('render script',1),('wait',2)): v=sorted(f[i] for f in F); print('  %-14s mid %.1f p95 %.1f p99 %.1f max %.1f'%(n,med(v),v[int(N*.95)],v[int(N*.99)],v[-1]))
keys=sorted({k for f in F for k in f[3]})
for k in keys: v=sorted(f[3].get(k,0) for f in F); print('  %-9s mid %.1f p95 %.1f max %.1f sum %.0f frames %d'%(k,med(v),v[int(N*.95)],v[-1],sum(v),sum(x>0 for x in v)))
print('worst frames'); 
for i in sorted(sorted(range(N),key=lambda i:-tot[i])[:14]): f=F[i]; print('  #%d %.0f ms (step %.1f script %.1f wait %.0f) patches %d building %d '%(i,tot[i],f[0],f[1],f[2],f[6],f[7]),{k:round(v) for k,v in f[3].items() if k not in('draws','getParam')},'draws',f[3].get('draws'))
if os.environ.get('SER'):
    S=int(os.environ['SER']); print('series: frame, wait, draws, patches, alt, speed')
    for i in range(0,N,S): g=F[i:i+S]; print('  ',i,round(med([f[2] for f in g])),round(max(f[2] for f in g)),g[0][3].get('draws'),g[0][6],round(g[0][4],2),round(g[0][5],2))
