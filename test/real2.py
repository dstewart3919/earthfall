import json
await pg.wait_for_timeout(4000); await ef("__ef.warm.then(()=>1)")
for i in range(80):
    await pg.wait_for_timeout(1500)
    if await ef("__ef.WORLDS[5].warmed"): break
await pg.wait_for_timeout(9000)
cdp=await pg.context.new_cdp_session(pg); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval',{'interval':1000}); await cdp.send('Profiler.start')
await ef("""(()=>{window.G=[];const t0=performance.now();let l=t0;const f=()=>{const n=performance.now();G.push([Math.round(n-l),Math.round(n-t0),__ef.Jump.phase||(__ef.Jump.wait?"plot":null),+__ef.Jump.t.toFixed(2),__ef.renderer.info.programs.length,Math.round((n-t0))]);l=n;requestAnimationFrame(f)};requestAnimationFrame(f);__ef.place(20,20,900);__ef.go('jump',__ef.WORLDS[5]);return 1})()""")
await pg.wait_for_timeout(70000); p=(await cdp.send('Profiler.stop'))['profile']; json.dump(p,open('/tmp/prof.json','w'))
print(await ef("JSON.stringify(G.slice().sort((a,b)=>b[0]-a[0]).slice(0,14))"))
