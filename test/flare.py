await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def sunward(name, off=(0,0)):
    await ef("(()=>{const S=__ef.Ship,s=__ef.WORLDS[10],to=(s.C||new __ef.V3()).clone().sub(S.pos).normalize(),u=S.pos.clone().normalize(),r=to.clone().cross(u).normalize(),v=r.clone().cross(to);__ef.face(S.pos.clone().addScaledVector(to.addScaledVector(r,%f).addScaledVector(v,%f),1e5));S.landed=false})()"%off); await steps(30,1/30); await ef("__ef.settle()"); await shot(name)
for lat,lon,alt,n in [(38.5,-105,4,'g'),(38.5,-105,600,'o')]:
    await ef(f"__ef.place({lat},{lon},{alt});__ef.Ship.landed=false;__ef.Ship.throttle=0"); await steps(3)
    await sunward(n+'0'); await sunward(n+'1',(.25,-.2)); await sunward(n+'2',(-.2,.35))

await ef("__ef.state.dirty=true"); await steps(2,1/30); await shot('od'); await ef("__ef.state.dirty=false")
a=[await ef("__ef.Ship.struck=.2;0")]; await steps(1,1/30); print('knock',await ef("__ef.Ship.scuff")); await steps(900,1/30); print('30 s',await ef("__ef.Ship.scuff"))
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='')"); print(await ef("(()=>{const b=document.getElementById('bLens'),o=[b.textContent];b.click();o.push(b.textContent,__ef.state.dirty);b.click();o.push(b.textContent);document.getElementById('time').hidden=false;return o})()")); await shot('ot')
