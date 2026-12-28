import json,os
await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("__ef.landfall(__ef.WORLDS[10],null)"); await steps(40,1/30); await ef("__ef.render()"); await pg.wait_for_timeout(500)
PR=os.environ.get('PRIME')
if PR: await ef('__ef.primeAll()'); await steps(3,1/30); await ef('__ef.render()')
T=int(os.environ.get('TO','5'))
cdp=await pg.context.new_cdp_session(pg); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{'interval':500}); await cdp.send('Profiler.start')
R=await ef("""(async()=>{const out=[],gl=document.getElementById('c').getContext('webgl2'),px=new Uint8Array(4);let last=performance.now();const lt=[];new PerformanceObserver(l=>{for(const e of l.getEntries())lt.push([e.startTime,e.duration])}).observe({entryTypes:['longtask']});
__ef.go('jump',__ef.WORLDS[%d]);const t0=performance.now();let seen=new Set(__ef.renderer.info.programs),progs=seen.size;const nw=[];
for(let i=0;i<460;i++){const a=performance.now();__ef.step(1/30);const b=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const c=performance.now();const n=__ef.renderer.info.programs.length;for(const p of __ef.renderer.info.programs)if(!seen.has(p)){seen.add(p);const f=gl.getShaderSource(p.fragmentShader);nw.push([i,p.name,f.length,f.slice(-260)])}out.push([Math.round(a-t0),__ef.Jump.phase||(__ef.Jump.wait?"plot":null),+__ef.Jump.t.toFixed(2),Math.round(b-a),Math.round(c-b),Math.round(a-last),n-progs]);progs=n;last=c;await new Promise(r=>setTimeout(r,4));if(!__ef.Jump.on&&!__ef.Jump.wait&&i>20)break}return {out,nw,lt:lt.map(x=>[Math.round(x[0]-t0),Math.round(x[1])])}})()"""%T)
p=(await cdp.send('Profiler.stop'))['profile']; json.dump(p,open('/tmp/prof.json','w')); json.dump(R,open('/tmp/lag.json','w'))
O=R['out']; import statistics as s
print('n',len(O),'median step',s.median(o[3] for o in O),'render',s.median(o[4] for o in O),'gap',s.median(o[5] for o in O))
for o in O:
    if o[3]>25 or o[5]>40 or o[6]>0 or o[4]>900: print(o)

for q in R['nw']: print(q)
