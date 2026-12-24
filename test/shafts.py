await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<11;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[4])})()"
async def sunward(name, off=(0,0)):
    await ef("(()=>{const S=__ef.Ship,s=__ef.WORLDS[10],to=(s.C||new __ef.V3()).clone().sub(S.pos).normalize(),u=S.pos.clone().normalize(),r=to.clone().cross(u).normalize(),v=r.clone().cross(to);__ef.face(S.pos.clone().addScaledVector(to.addScaledVector(r,%f).addScaledVector(v,%f),1e5));S.landed=false})()"%off); await steps(30,1/30); await ef("__ef.settle()"); await shot(name); print(name,await ef(T),'ms')
await ef("__ef.place(38.5,-105,600);__ef.Ship.landed=false;__ef.Ship.throttle=0;__ef.Shed.Shed.rime=0"); await steps(3)
await sunward('s0',(0,.27)); await sunward('s1',(.12,.22)); await sunward('s2',(-.22,.12)); await sunward('s3')
await ef("__ef.place(38.5,-105,4);__ef.Ship.landed=false"); await steps(3); await sunward('s4',(0,.27))
await ef("__ef.landfall(__ef.WORLDS[0],null)"); 
for k in range(70): await steps(1,1/30)
await ef("__ef.settle()"); await shot('s5')
