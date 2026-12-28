import json, os
# which shaders get built the first time something happens (here: a jump to the sun), and how they differ from ones already built
await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(3000)
for i in range(6): await steps(5); await ef("__ef.render()")
await ef("(window.P0=new Map(__ef.renderer.info.programs.map(p=>[p.id,p])),1)")
print(await ef(os.environ.get('PRE',"(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)")))
for i in range(4): await steps(5); await ef("__ef.render()")
def rep(tag): return f"""(()=>{{const out=[];for(const p of __ef.renderer.info.programs){{if(P0.has(p.id))continue;P0.set(p.id,p);let best=null,bd=1e9;const a=p.cacheKey.split(',');for(const q of P0.values()){{if(q===p||q.name!==p.name)continue;const b=q.cacheKey.split(',');if(Math.abs(a.length-b.length)>3)continue;let d=0;for(let i=0;i<Math.max(a.length,b.length);i++)if(a[i]!==b[i])d++;if(d<bd){{bd=d;best=b}}}}const diff=[];if(best)for(let i=0;i<a.length;i++)if(a[i]!==best[i])diff.push(i+':'+String(best[i]).slice(0,40)+'=>'+String(a[i]).slice(0,40));out.push(['{tag}',p.name,p.cacheKey.length,bd,diff.slice(0,6)])}}return JSON.stringify(out)}})()"""
print('after place:',await ef(rep('place')))
await ef("""(()=>{const r=__ef.renderer,o=r.renderBufferDirect.bind(r);window.SEEN=new Set();window.NEWD=[];window.REC=false;r.renderBufferDirect=function(c,s,g,m,ob,gr){const k=m.uuid+g.uuid;if(!SEEN.has(k)){SEEN.add(k);if(REC){const ch=[];let q=ob;while(q){ch.push((q.name||q.type));q=q.parent}NEWD.push([m.type,m.name,Object.keys(g.attributes).join(' '),ch.slice(0,7).join(' < '),r.getRenderTarget()?r.getRenderTarget().width+'x'+r.getRenderTarget().height:'screen'])}}return o(c,s,g,m,ob,gr)};return 1})()""")
for i in range(4): await steps(5); await ef("__ef.render()")
await ef("(()=>{const gl=__ef.renderer.getContext(),o=gl.getActiveUniform.bind(gl);window.UNI=0;gl.getActiveUniform=function(a,b){UNI++;return o(a,b)};window.REC=true;return 1})()")
print(await ef(os.environ.get('ACT',"(__ef.go('jump',__ef.WORLDS[10]),1)")))
for i in range(int(os.environ.get('N','40'))):
    await steps(int(os.environ.get('K','6'))); await ef("__ef.render()"); r=json.loads(await ef(rep('f%d'%i)))
    nd=json.loads(await ef('JSON.stringify([NEWD.splice(0),window.UNI||0])')); await ef('(window.UNI=0,1)')
    if nd[0] or nd[1]: print('frame',i,'uniform reads',nd[1],[x for x in nd[0]][:8])
    for x in r: print(x, await ef("JSON.stringify([__ef.Jump.on,__ef.Jump.phase,__ef.here().name])"))
