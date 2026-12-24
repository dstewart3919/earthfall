await steps(3); await ef("__ef.place(30,-60,300)"); await ef("document.getElementById('bWorld').click()"); await steps(8); await shot('u0'); await ef("[...document.querySelectorAll('.drow')].find(r=>r.textContent.includes('rings')).querySelector('button').click()")
for q in range(200):
    await steps(6,1/30); await pg.wait_for_timeout(15)
    if q>20 and not await ef('__ef.Jump.on'): break
print(await ef('__ef.Ship.regime()'),await ef('__ef.Ship.speed')); await steps(30,1/30); await ef('__ef.settle()'); await shot('u1')
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4);let m=1e9;for(let i=0;i<4;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);m=Math.min(m,performance.now()-t)}return Math.round(m)})()"
print('ms with ice',await ef(T)); await ef("__ef.Ice.group.visible=false"); print('without',await ef(T))
n=0; await ef("(()=>{const S=__ef.Ship;S.pos.z=S.at.C.z;S.throttle=1;S.boost=true;S.snapCamera()})()")
for k in range(900):
    await steps(1,1/30)
    if await ef("__ef.state.shake")>.8: n+=1
    if k%60==0: await ef("(()=>{const S=__ef.Ship;const w=S.at,p=w.inw(S.pos.clone().sub(w.C));p.z=0;S.pos.copy(w.outw(p).add(w.C))})()")
print('bumps',n); await ef("document.getElementById('bView').click()"); await steps(8); await shot('u2')
await ef("__ef.go('jump',__ef.WORLDS[0])")
for q in range(200):
    await steps(6,1/30); await pg.wait_for_timeout(10)
    if q>20 and not await ef('__ef.Jump.on'): break
print(await ef('__ef.Ship.regime()'))
