# what the ship costs a frame, drawn alone, from behind and from above (SW="ship=first" for the Dagger of v99)
await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("(__ef.place(20,-100,8),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"); await steps(10); await ef("__ef.render()")
print('cost',await ef("""(()=>{const P=__ef.Post,r=__ef.renderer,g=r.getContext(),f=new Float32Array(4),s=__ef.front,C=__ef.camera,L=[];s.traverse(o=>{if(/^Obsidian_Dagger(_\\d)?$/.test(o.name)&&o.isMesh)L.push(o)});
const sync=()=>{r.setRenderTarget(P.lit);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,f)};const med=on=>{const T=[];L.forEach(o=>o.visible=on);for(let i=0;i<21;i++){r.setRenderTarget(P.lit);r.clear();sync();const a=performance.now();r.render(s,C);sync();T.push(performance.now()-a)}L.forEach(o=>o.visible=true);return T.sort((a,b)=>a-b)[10]};
const p=C.position.clone(),out=[];for(const up of [0,1]){if(up){const c=new __ef.V3().setFromMatrixPosition(L[0].matrixWorld);C.position.copy(c).add(new __ef.V3(0,0,1).transformDirection(L[0].matrixWorld).multiplyScalar(.01)).add(new __ef.V3(0,1,0).transformDirection(L[0].matrixWorld).multiplyScalar(.11));C.lookAt(c);C.updateMatrixWorld()}med(true);out.push(+(med(true)-med(false)).toFixed(1))}return L.length+' pieces, ms behind / above: '+out.join(' / ')})()"""))
await ef("(__ef.place(30,10,0.02),1)")
