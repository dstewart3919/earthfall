R="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<5;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[1])})()"
L="(()=>{let s=0,m=0;for(let i=0;i<45;i++){const t=performance.now();__ef.step(1/30);const d=performance.now()-t;s+=d;m=Math.max(m,d)}return (s/45).toFixed(1)+' ms worst '+m.toFixed(0)})()"
I="(()=>{const f=__ef.renderer.info;f.autoReset=false;f.reset();__ef.render();const r=f.render.calls+' calls '+Math.round(f.render.triangles/1000)+'k tri '+f.programs.length+' prog';f.autoReset=true;return r})()"
async def say(n): print(n.ljust(20),'draw',await ef(R),'| logic',await ef(L),'|',await ef(I))
S="__ef.WORLDS[10]"
await ef('__ef.warm.then(()=>1)'); await steps(5); await ef("__ef.settle()"); await say('ground'); await ef("__ef.setMode('strike')"); await steps(8); await ef("__ef.settle()"); await say('orbit')
await ef(f"__ef.look({S})"); await steps(10); await say('sun calm'); D=f"{S}.eye.clone().normalize()"
await ef(f"{S}.end.Weapons.antimatter({D})&&0"); await ef(f"{S}.end.Weapons.moon({D}.applyAxisAngle(new __ef.V3(0,0,1),.5))&&0"); await steps(110,1/30); await say('sun hit')
await ef(f"{S}.state.integ=.2"); await steps(300,1/30); await say('sun wild'); await ef("__ef.Star.debug.end()"); await steps(260,1/30); await say('sun swelling'); await steps(260,1/30); await say('sun burst'); await steps(240,1/30); await say('sun +10s')
await ef("__ef.look(__ef.WORLDS[0])"); await steps(120,1/30); await ef("__ef.settle()"); await say('earth after blast')
await ef(f"{S}.end.rebuild()"); await ef("__ef.WORLDS[0].end.rebuild()"); await steps(5); await ef("__ef.state.integ=.0001"); await ef("__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].eye.clone().normalize(),300,1)"); await steps(60,1/30); await say('earth burning')
for k in range(80):
    await steps(8,1/30); await pg.wait_for_timeout(15)
    if await ef("__ef.state.phase")=='gone': break
await steps(20,1/30); await say('earth burst'); await steps(300,1/30); await say('wreck')
