S="__ef.WORLDS[10]"
await ef('__ef.warm.then(()=>1)'); await steps(3)
await ef("(()=>{const B=new __ef.THREE.Box3().setFromObject(__ef.Ship.model);window.SZ=B.getSize(new __ef.V3()).toArray()})()") if await ef("!!__ef.THREE") else None
async def run(mode):
    await ef("window.PL=[]"); await ef(f"(()=>{{for(const w of __ef.WORLDS){{if(w._pp)continue;const o=w.Waves.pulse;w._pp=1;w.Waves.pulse=function(a,k,d){{PL.push([+__ef.Star.debug.t.toFixed(1),__ef.WORLDS[10].state.phase,w.name,+k.toFixed(2)]);return o.call(this,a,k,d)}}}}}})()")
    await ef("(()=>{const o=__ef.Sound;if(o&&!o._l){o._l=1;for(const k of ['boom','sonic','whoosh']){const f=o[k];o[k]=(...a)=>{PL.push([(new Error().stack.split('\\n')[2]||'')+(new Error().stack.split('\\n')[3]||''),'SOUND '+k,+__ef.Star.debug.t.toFixed(1),__ef.WORLDS[10].state.phase]);return f&&f(...a)}}}})()"); print(await ef("!!__ef.Sound")); await ef("__ef.Star.debug.end()"); await steps(46*30,1/30); print('during',await ef("PL.length")); await ef("PL.length=0")
    for i in range(24): await steps(150,1/30)
    print(mode,await ef("JSON.stringify(PL)")); await ef(f"{S}.end.rebuild()"); await steps(20,1/30)
await run('ground')
