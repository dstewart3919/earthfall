# how much of the main scene and of the ship is triangles and how much is pixels: the same drawing with all but one pixel cut away
await ef("__ef.warm.then(()=>1)"); await steps(3)
H="""(()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,px=new Float32Array(4),cam=__ef.camera,G=__ef.here().ground.group;const sync=()=>g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);
const t=(w,sc)=>{const D=[];P.scene.scissorTest=sc;P.scene.scissor.set(0,0,1,1);for(let i=0;i<9;i++){r.setRenderTarget(P.scene);r.autoClear=false;r.clear();sync();const a=performance.now();r.render(w,cam);sync();D.push(performance.now()-a)}D.sort((a,b)=>a-b);r.autoClear=true;P.scene.scissorTest=false;return Math.round(D[4]*10)/10};
__ef.render();const i=r.info;i.autoReset=false;i.reset();r.setRenderTarget(P.scene);r.render(__ef.world,cam);const n=[i.render.calls,i.render.triangles];i.autoReset=true;return JSON.stringify({scene:t(__ef.world,false),cut:t(__ef.world,true),ship:t(__ef.front,false),shipcut:t(__ef.front,true),calls:n[0],tris:n[1]})})()"""
for n,la,lo,h in (('low',40.7,-74,0.6),('hills',46.8,-121.8,4),('30 km',40.7,-74,30),('orbit',40.7,-74,900),('high',0,0,9000)):
    await ef(f"(__ef.place({la},{lo},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3,0.001); await ef("__ef.settle()"); await steps(1,0.001); print(n,await ef(H))
await ef("(__ef.setMode('strike'),1)"); await steps(4); print('strike',await ef(H)); await ef("(__ef.fire('asteroid'),1)"); await steps(120,1/30); print('burning',await ef(H))
