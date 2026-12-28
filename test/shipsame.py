# the ship close up, from four sides and in two lights, for comparing two builds
await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("(__ef.place(23,10,30,__ef.WORLDS[0]),1)")
import os
P=os.environ.get('P','n_')
T="""(()=>{const r=__ef.renderer,g=r.getContext(),px=new Float32Array(4),P=__ef.Post,D=[];for(let i=0;i<15;i++){r.setRenderTarget(P.scene);r.clear();g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);const a=performance.now();r.render(__ef.front,__ef.camera);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);D.push(performance.now()-a)}D.sort((a,b)=>a-b);return +D[7].toFixed(1)})()"""
for i,(x,y) in enumerate([(0,0),(1.5,0.2),(3.0,0.5),(0.5,1.2),(2.3,-0.5)]):
    await ef(f"(()=>{{const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;S.lookX={x};S.lookY={y};S.lookT=0;__ef.state.t=100;return 1}})()"); await steps(1,0.0001); await ef(f"(()=>{{const S=__ef.Ship;S.lookX={x};S.lookY={y};S.lookT=0;S.snapCamera();return 1}})()"); await steps(1,0.0001); await shot(f"{P}ship{i}"); print(i,await ef(T),'ms')
