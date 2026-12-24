T="((n)=>{const r=__ef.renderer,g=r.getContext(),px=new Uint8Array(4);let a=[];for(let i=0;i<n;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[1])})(4)"
J="(()=>{let s=0,m=0;for(let i=0;i<40;i++){const t=performance.now();__ef.step(1/60);const d=performance.now()-t;s+=d;m=Math.max(m,d)}return (s/40).toFixed(2)+' worst '+m.toFixed(1)})()"
async def go(n): await steps(30); await ef(T); print(n, await ef(T), 'logic', await ef(J))
await steps(3); await ef("__ef.raise(12)"); await ef("__ef.Ship.arrive(__ef.WORLDS[12],'belt')"); await go('belt')
P="__ef.WORLDS.find(w=>w.name=='pulsar')"; await ef(f"__ef.Ship.arrive({P})"); await go('pulsar')
await ef("__ef.raise(5)"); await ef("__ef.Ship.arrive(__ef.WORLDS[5])"); await go('jupiter')
await ef("__ef.raise(6)"); await ef("__ef.Ship.arrive(__ef.WORLDS[6],'rings')"); await go('rings')
await ef("__ef.visit('TRAPPIST-1','rock')"); await steps(30); await ef("__ef.settle()"); await go('exo')
print('map',await ef("(()=>{__ef.landfall(__ef.WORLDS[0]);__ef.openMap();for(let i=0;i<30;i++)__ef.mapFrame(.1);const g=__ef.renderer.getContext(),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<5;i++){__ef.mapFrame(.016);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/5)})()"))
t=await ef("(async()=>{const a=performance.now();await __ef.visit('Ross 128','rock');return Math.round(performance.now()-a)})()"); print('dress',t)
