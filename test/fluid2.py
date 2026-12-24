T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[2])})()"
S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef(f"__ef.landfall({S})"); await steps(10,1/30); print('calm',await ef(T))
D=f"{S}.eye.clone().normalize()"; Z="new __ef.V3(0,0,1)"
# hover low, hit it nearby
await ef(f"(()=>{{const w={S},u=__ef.Ship.pos.clone().sub(w.C).normalize();__ef.Ship.pos.copy(w.C).addScaledVector(u,695700+3000);__ef.Ship.snapCamera()}})()"); await steps(5,1/30); print(await ef("__ef.Ship.alt")); await shot('m0'); print('low calm',await ef(T))
await ef(f"{S}.end.Weapons.antimatter({D}.applyAxisAngle({Z},.12))&&0")
last=0
for n,t in [('m1',2.4),('m2',4),('m3',8)]: await steps(round((t-last)*30),1/30); last=t; await shot(n); print(n,await ef("__ef.Ship.alt"))
print('low waves',await ef(T)); await ef(f"{S}.end.Weapons.moon({D})&&0"); await steps(110,1/30); print('pit under ship',await ef("__ef.Ship.alt")); await shot('m4')
await ef(f"{S}.state.integ=.3"); await steps(200,1/30); print('wild',await ef("__ef.Ship.alt"),await ef(T)); await shot('m5')
await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(30,1/30); print('orbit wild',await ef(T)); await shot('m6'); await ef("__ef.Star.debug.end()"); await steps(150,1/30); await shot('m7'); await steps(180,1/30); await shot('m8')
