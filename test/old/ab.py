R="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[1])})()"
async def ab(n):
    print(n,'all on',await ef(R)); await ef("__ef.fx.noHeat=1"); print('  no heat waves',await ef(R))
    await ef("window.UF=__ef.Post.uF;Object.defineProperty(UF.uHaze,'value',{get:()=>0,set(){},configurable:true})"); print('  no haze either',await ef(R)); await ef("delete UF.uHaze.value;UF.uHaze.value=1;__ef.fx.noHeat=0")
    await ef("window.L2=__ef.EARTH?0:0"); 
    for q in ('Billow','Embers'): pass
    kids=await ef("(()=>{const g=__ef.WORLDS[0].end.group.children;window.GK=[...g];return g.map((c,i)=>i+':'+c.type+(c.isInstancedMesh?'i'+c.count:'')+(c.visible?'':'-')+':'+(c.material?(c.material.type+'/'+Object.keys(c.material.uniforms||{}).slice(0,3)):'')+(c.geometry&&c.geometry.index?':'+Math.round(c.geometry.index.count/3):''))})()"); print(len(kids)); base=await ef(R)
    seen={}
    for i,k in enumerate(kids):
        key=k.split(':',1)[1].rsplit(':',1)[0]
        seen.setdefault(key,[]).append(i)
    for key,ix in seen.items():
        await ef(f"{ix}.forEach(i=>{{GK[i]._v=GK[i].visible;GK[i].visible=false}})"); t=await ef(R); await ef(f"{ix}.forEach(i=>GK[i].visible=GK[i]._v)"); print('  without',len(ix),key[:90],t,'of',base)
await ef('__ef.warm.then(()=>1)'); await steps(5); await ef("__ef.setMode('strike')"); await steps(5); await ef("__ef.state.integ=.0001"); await ef("__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].eye.clone().normalize(),300,1)")
for k in range(110):
    await steps(8,1/30); await pg.wait_for_timeout(15)
    if await ef("__ef.state.phase")=='gone': break
await steps(20,1/30); await ab('burst'); await steps(300,1/30); await ab('wreck')
