T="(async()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<9;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[4])})()"
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("__ef.place(38.5,-105,4);__ef.Ship.landed=false;__ef.Ship.throttle=1"); await steps(20,1/30); await ef("__ef.settle()")
for m in [.5,1.05,3,.5,1.05,3]:
    for i in range(20): await ef(f"__ef.Ship.speed={m}*.34"); await steps(1,1/30)
    print(m, await ef(T),'ms')
