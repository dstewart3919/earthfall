await ef("__ef.warm.then(()=>1)"); await steps(3)
H="""(async()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,px=new Float32Array(4),w=__ef.world,cam=__ef.camera;const sync=()=>g.readPixels(0,0,1,1,g.RGBA,g.HALF_FLOAT===0?0:g.FLOAT,px);
const t=(clear,f)=>{const D=[];for(let i=0;i<7;i++){r.setRenderTarget(P.scene);r.autoClear=false;if(clear)r.clear();sync();const a=performance.now();f();sync();D.push(performance.now()-a)}D.sort((a,b)=>a-b);r.autoClear=true;return Math.round(D[3]*10)/10};
__ef.render();const G=__ef.here().ground.group,all=t(true,()=>r.render(w,cam));const kids=w.children.filter(o=>o.visible);const hide=o=>{o.visible=false};
r.setRenderTarget(P.scene);r.clear();r.autoClear=false;r.render(w,cam);const again=t(false,()=>r.render(w,cam));
const each={};for(const o of kids){o.visible=false;const x=t(true,()=>r.render(w,cam));o.visible=true;const d=all-x;if(Math.abs(d)>3)each[(o.name||o.type)+'#'+w.children.indexOf(o)]=Math.round(d*10)/10}
let q=0,h=0;G.traverseVisible(m=>{if(m.isMesh){if(m.material===__ef.here().ground.quick)q++;else h++}});
return JSON.stringify({all,again,each,q,h})})()"""
for n,la,lo,h in (('low',40.7,-74,0.6),('hills',46.8,-121.8,4),('30 km',40.7,-74,30),('orbit',40.7,-74,900)):
    await ef(f"(__ef.place({la},{lo},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3,0.001); await ef("__ef.settle()"); await steps(1,0.001); print(n,await ef(H))
S="""(()=>{const f=__ef.Ship.model,o=[];let t=0;f.traverse(m=>{if(m.isMesh){const n=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3;t+=n;o.push([m.name.slice(0,14),n,m.material.type,m.material.transparent,m.visible])}});return JSON.stringify([t,o.length,o.slice(0,30)])})()"""
print('ship',await ef(S))
