# jump to the nebula, fly in, look about, and back
async def wait(cond,n=300,k=6):
    for q in range(n):
        await steps(k,1/30); await pg.wait_for_timeout(8)
        if await ef(cond): return q
    return -1
await steps(3); await ef("__ef.place(40.7,-74,300)"); await ef("__ef.go('jump',__ef.WORLDS[11])"); await pg.wait_for_timeout(1500); await steps(30); print('jumped',await wait("!__ef.Jump.on")); await shot('n0'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.speed])"))
N="__ef.WORLDS[11]"
async def at(p,q,n): await ef(f"(()=>{{const W={N},S=__ef.Ship;S.pos.copy(W.C).addScaledVector(new __ef.V3({p}),W.R);S.throttle=0;S.speed=0;__ef.face(W.C.clone().addScaledVector(new __ef.V3({q}),W.R))}})()"); await steps(2); await ef(f"__ef.face({N}.C.clone().addScaledVector(new __ef.V3({q}),{N}.R))"); await steps(2); await shot(n)
await at('.3,.15,.25','.02,.05,.02','n1'); await at('.12,.10,.12','-.4,-.36,-.45','n2'); await at('.05,.12,.12','-.30,-.36,-.42','n3'); await at('.05,.05,0','.6,-.2,.1','n4'); await at('-.75,.55,.5','0,0,0','n5')
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4);let m=1e9;for(let i=0;i<3;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);m=Math.min(m,performance.now()-t)}return Math.round(m)})()"
print('ms',await ef(T)); await ef("__ef.go('jump',__ef.WORLDS[0])"); await steps(20); print('back',await wait("!__ef.Jump.on")); await shot('n6'); print(await ef("JSON.stringify([__ef.Ship.regime(),__ef.Ship.at.name])"))
