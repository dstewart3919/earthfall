import os
P=os.environ.get('P','cs')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};one();one();const D=[];for(let i=0;i<4;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[1])})()"""
i=0
# by day, over cloud: offsets from the point under the sun (degrees), chosen for the most cloud among a few
import math
sun=await ef("(()=>{const s=__ef.WORLDS[0].sun;return [Math.asin(s.z)*57.2958,Math.atan2(s.y,s.x)*57.2958]})()")
SPOTS=[(-38,20),(38,-25),(-52,-40),(8,30),(50,45),(-45,72),(-20,-10)]
VIEWS=[(0,50,-.5),(0,90,-.45),(1,130,-.6),(2,200,-.5),(2,200,-1.8),(3,300,-.7),(4,450,-.6),(5,250,-.35),(6,700,-.9),(5,90,-.4)]
for k,h,dn in VIEWS:
    la=max(-70,min(70,sun[0]+SPOTS[k][0])); lo=sun[1]+SPOTS[k][1]
    await ef(f"(()=>{{__ef.place({la},{lo},{h});const S=__ef.Ship,q=S.at,u=S.pos.clone().sub(q.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,{dn}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();__ef.state.t=100;return 1}})()")
    await steps(1,0.0001); await ef("__ef.settle()"); await ef("(__ef.state.t=100,__ef.state.shake=0,1)"); await steps(1,0.00001); await shot(f'{P}_{i}'); print(i,h,await ef(T),'ms'); i+=1
