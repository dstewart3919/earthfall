# the first time the sea is made ready: how long each frame of it takes
await ef("__ef.warm.then(()=>1)"); await steps(3)
print(await ef("""(async()=>{const S=__ef.WORLDS[0].Surf,r=__ef.renderer,g=r.getContext(),px=new Uint8Array(4),L=[];__ef.place(27,-79,1,__ef.WORLDS[0]);S.prepare();
for(let i=0;i<160;i++){const a=performance.now();__ef.step(1,1/60);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);const d=performance.now()-a;L.push(Math.round(d));await new Promise(r=>setTimeout(r,25))}return JSON.stringify(L.filter(v=>v>6))+' ready '+!!S.U.tWa.value})()"""))
