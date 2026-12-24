S="__ef.WORLDS[10]"
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[2])})()"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.Star.debug.end()"); last=0
for n,t in (('w0',15),('w1',26),('w2',35),('w3',41),('w4',43.5),('w5',47)):
    await steps(round((t-last)*30),1/30); last=t; await ef(f"__ef.face({S}.C)"); await steps(1,.001); await shot(n)
print(await ef(f"[{S}.state.phase,__ef.WORLDS.map(w=>w.state.phase=='gone'?w.name:'').join(' ')]")); await ef(f"{S}.end.rebuild()"); await steps(30,1/30); print(await ef(f"[{S}.G,{S}.state.phase,__ef.WORLDS[3].state.phase]"))
await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(10); await ef("__ef.Star.debug.end()"); await steps(39*30,1/30); await ef(f"{S}.end.rebuild()"); await steps(20,1/30); await shot('w6'); print('rebuilt mid fall',await ef(f"[{S}.G,{S}.end.orbit.dist/6371]"))
await ef("__ef.visit('Betelgeuse','star')"); await steps(20,1/30); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(10); await ef("__ef.Star.debug.end()"); await steps(30*30,1/30); await shot('w7'); await steps(round(11.7*30),1/30); await shot('w8'); print('ms',await ef(T)); await steps(60,1/30); await shot('w9'); await steps(150,1/30); await shot('wa')
