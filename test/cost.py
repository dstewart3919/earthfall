import json, os
# what one frame costs (step + draw, waiting for the graphics work to finish), before and after another world is awake
await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(2000)
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{const t=performance.now();__ef.step(1,1/60);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return [a-t,performance.now()-a]};for(let i=0;i<6;i++)one();const S=[],D=[];for(let i=0;i<%d;i++){const [s,d]=one();S.push(s);D.push(d);await new Promise(f=>setTimeout(f,0))}S.sort((a,b)=>a-b);D.sort((a,b)=>a-b);return JSON.stringify({step:+S[S.length>>1].toFixed(1),draw:+D[D.length>>1].toFixed(1),drawMax:+D[D.length-1].toFixed(1)})})()""" % int(os.environ.get('N','24'))
print('pad, Earth only     ', await ef(T))
print(await ef("__ef.raise(%s).then(()=>1)"%os.environ.get('W','1'))); await pg.wait_for_timeout(8000)
for i in range(6): await steps(4); await ef("__ef.settle()"); await pg.wait_for_timeout(700)
print('pad, + world awake  ', await ef(T), await ef("JSON.stringify(__ef.WORLDS[%s].ground.stats)"%os.environ.get('W','1')))
await pg.wait_for_timeout(15000)
print('pad, 15 s later     ', await ef(T))
