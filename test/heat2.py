T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<9;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[2])})()"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(10); await ef("__ef.Star.debug.end()"); await steps(300,1/30)
print('with',await ef(T)); await ef("__ef.fx.noHeat=1"); print('without',await ef(T))
