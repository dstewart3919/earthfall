# what the engines cost: the ship's own pass with and without them, in air and in space, at full throttle and on boost
await ef("__ef.warm.then(()=>1)"); await steps(3)
T="""(()=>{const r=__ef.renderer,g=r.getContext(),px=new Float32Array(4),P=__ef.Post,E=[];__ef.front.traverse(m=>{const u=m.material&&m.material.uniforms;if(u&&u.uGain)E.push(m)});const t=()=>{const D=[];for(let i=0;i<15;i++){r.setRenderTarget(P.scene);r.clear();g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);const a=performance.now();r.render(__ef.front,__ef.camera);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);D.push(performance.now()-a)}D.sort((a,b)=>a-b);return D[7]};__ef.render();const v=E.map(m=>m.visible),a=t();E.forEach(m=>m.visible=false);const b=t();E.forEach((m,i)=>m.visible=v[i]);return [+a.toFixed(1),+(a-b).toFixed(1)]})()"""
for h in (5,600):
    for k,b in ((0,'false'),(1,'false'),(1,'true')):
        await ef(f"(__ef.place(20,-60,{h},__ef.WORLDS[0]),__ef.Ship.landed=false,__ef.Ship.throttle={k},__ef.Ship.boost={b},1)"); await steps(40,1/30); print(h,'km throttle',k,'boost',b,'ship ms, of it engines',await ef(T))
