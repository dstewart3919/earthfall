import os
P=os.environ.get('P','hs'); H="__ef.WORLDS[24]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef(f"(__ef.landfall({H},null),1)"); await steps(2,1/60)
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<3;i++)one();const D=[];for(let i=0;i<9;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[2])})()"""
i=0
for x,y,z,l in [(12.5,1,-1.6,0),(9,2.2,-1.5,0),(5,1,2.5,0),(3.2,.6,.25,0),(2.3,.4,-.3,0),(9,0,-6,0),(8,1,.6,1),(1.7,.3,.1,1),(1.15,.2,-.05,1),(1.02,.05,-.02,1)]:
    await ef(f"(()=>{{const w={H},S=__ef.Ship,k=w.R*0.07;__ef.Plunge&&(__ef.Plunge.Fall.on=true,__ef.Plunge.Fall.up=0);S.pos.copy(w.C).add(new __ef.V3({x},{y},{z}).multiplyScalar(k));__ef.face({l}?S.pos.clone().sub(w.C).multiplyScalar(3).add(w.C):w.C.clone());S.speed=0;S.throttle=0;S.snapCamera();__ef.state.t=50}})()")
    await steps(1,0.000001); await ef("(__ef.state.t=50,__ef.state.shake=0,1)"); await steps(1,0.000001); await shot(f'{P}{i:02d}'); print(i,(x,y,z),await ef(T),'ms'); i+=1
