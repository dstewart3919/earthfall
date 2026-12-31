S="__ef.WORLDS[10]"
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};one();one();const D=[];for(let i=0;i<9;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[4])})()"""
for mode in ('round',''):
    await pg.evaluate("m=>localStorage.setItem('space-engine-collapse',m)",mode); await pg.reload(); await pg.wait_for_function("window.__ef&&window.__ef.warm",timeout=120000); await ef('__ef.warm.then(()=>1)'); await steps(3)
    await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(6); await ef("__ef.Star.debug.end()"); o=[]; t=0
    for to in (15,30,40.5,43.5): await steps(round((to-t)*30),1/30); t=to; o.append(await ef(T))
    print(mode or 'new',o)
