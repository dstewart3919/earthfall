# the sun dies as seen from New York; the shell passes; the dark; the freeze; Rebuild
async def see(n): await pg.wait_for_timeout(120); await steps(1,1/60); await shot(n)
await steps(3); await ef("__ef.place(40.7,-74,1.2)"); await ef("__ef.face(__ef.sunPos)"); await steps(2); await ef("__ef.face(__ef.sunPos)"); await see('q0')
await ef("__ef.Star.debug.end()"); 
for i,n in enumerate([60,45,35,16,12,20,60,110,350]): await steps(n,1/10); await see('q%d'%(i+1)); print(i+1,await ef("JSON.stringify([__ef.WORLDS[10].state.phase,__ef.Star.debug.t.toFixed(1),__ef.Light.col.toArray().map(x=>+x.toFixed(2)),__ef.WORLDS[0].terra.ice.toFixed(2),__ef.fx.exposure.toFixed(2)])"))
await ef("__ef.setMode('strike')"); await steps(4); await ef('__ef.settle()'); await see('q10'); await ef("__ef.look(__ef.WORLDS[10])"); await steps(3); await see('q11'); await ef("document.getElementById('bRebuild').click()"); await steps(60,1/20); await see('q12'); print(await ef("JSON.stringify(__ef.WORLDS.map(w=>w.name+':'+w.state.phase))"))
