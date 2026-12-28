import json
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500); await ef("__ef.openMap()")
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4),D=[];for(let i=0;i<30;i++){const a=performance.now();__ef.mapFrame(0.03);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);if(i>8)D.push(performance.now()-a);await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[D.length>>1])})()"""
for S in (8.75,9.45,10.6,13.9):
    await ef(f"(__ef.Galaxy.Map.to={S},__ef.Galaxy.Map.hand=true,1)")
    for i in range(40): await ef("__ef.mapFrame(0.1)")
    print(S, await ef(T),'ms')
