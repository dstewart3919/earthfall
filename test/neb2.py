N="__ef.WORLDS[11]"
await steps(3); await ef("__ef.place(40.7,-74,300)"); await ef(f"__ef.go('jump',{N})"); await pg.wait_for_timeout(1500); await steps(30)
for q in range(300):
    await steps(6,1/30); await pg.wait_for_timeout(8)
    if await ef("!__ef.Jump.on"): break
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(()=>{{const W={N},S=__ef.Ship;S.pos.copy(W.C).addScaledVector(new __ef.V3(.30,.15,.25),W.R);S.speed=0;__ef.face(W.C.clone().addScaledVector(new __ef.V3(-.4,-.36,-.45),W.R))}})()"); await steps(3); await shot('u0')
await ef("document.getElementById('bFire').click()"); await steps(30,1/30); await shot('u1'); await steps(40,1/30); await shot('u2'); await steps(60,1/30); await shot('u3'); await steps(300,1/30); await shot('u4')
print(await ef('[__ef.renderer.info.programs.length]'))
await ef("__ef.Ship.throttle=1"); await steps(330,1/30); await shot('u5'); print(await ef("[__ef.Ship.speed]")); await ef(f"__ef.Ship.throttle=0;__ef.face({N}.C.clone().addScaledVector(new __ef.V3(.30,.15,.25),{N}.R))"); await steps(2); await shot('u6'); await ef(f"__ef.Ship.throttle=1;__ef.face({N}.C.clone().addScaledVector(new __ef.V3(.9,-.3,.25),{N}.R))"); await steps(260,1/30); await ef(f"__ef.face({N}.C.clone().addScaledVector(new __ef.V3(.27,.13,.22),{N}.R))"); await steps(2); await shot('u7')

T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[2])})()"
print('ms live',await ef(T)); await ef("__ef.Ship.throttle=0;__ef.Ship.speed=0"); await ef("document.getElementById('bFire').click()"); await steps(90,1/30); print('ms blast',await ef(T))
print('update ms',await ef("(()=>{const t=performance.now();for(let i=0;i<60;i++)__ef.step(1/60);return ((performance.now()-t)/60).toFixed(2)})()"))
