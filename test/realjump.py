# the real loop, everything as a player has it: wait for the quiet building, then jump
await pg.wait_for_timeout(4000); await ef("__ef.warm.then(()=>1)")
for i in range(130):
    await pg.wait_for_timeout(2500)
    if await ef("[5,2,4,6,3].every(i=>__ef.WORLDS[i].warmed)"): break
print('all built after',i*2.5+4,'s', await ef("[1,5,2,4,6,3].map(i=>[__ef.WORLDS[i].name,!!__ef.WORLDS[i].warmed,__ef.WORLDS[i].awake].join())"))
print(await ef("""(()=>{window.G=[];let l=performance.now();const f=()=>{const n=performance.now();G.push(n-l);l=n;requestAnimationFrame(f)};requestAnimationFrame(f);__ef.place(20,20,900);__ef.go('jump',__ef.WORLDS[5]);return 1})()"""))
await pg.wait_for_timeout(110000); print(await ef("[__ef.Ship.at.name,__ef.Jump.phase,G.length,Math.round(Math.max(...G)),G.slice().sort((a,b)=>b-a).slice(0,6).map(Math.round),Math.round(G.slice().sort((a,b)=>a-b)[G.length>>1])]"))
