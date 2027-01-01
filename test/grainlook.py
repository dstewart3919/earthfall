# moving grain against the still one: a still eye, the picture after 40 frames, how much it flickers over 16, ms a frame
import os,json
O=os.environ.get('OUT','gl')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def look(n):
    for k in range(int(os.environ.get('FR','40'))): await ef("(__ef.render(),1)")
    r=await ef("""(()=>{const P=__ef.Post,r=__ef.renderer,g=r.getContext();let S,Q,n=0;const T=[];for(let i=0;i<16;i++){const t=performance.now();__ef.render();const L=P.lit;r.setRenderTarget(L);const w=L.width,h=L.height,x0=w*.1|0,y0=h*.45|0,W=w*.8|0,H=h*.45|0,b=new Float32Array(W*H*4);g.readPixels(x0,y0,W,H,g.RGBA,g.FLOAT,b);T.push(performance.now()-t);if(!S){S=new Float32Array(W*H);Q=new Float32Array(W*H)}n=W*H;for(let k=0;k<n;k++){let l=b[k*4]*.3+b[k*4+1]*.6+b[k*4+2]*.1;l=Math.sqrt(l/(1+l));S[k]+=l;Q[k]+=l*l}}r.setRenderTarget(null);let v=0,big=0;for(let k=0;k<n;k++){const d=Math.sqrt(Math.max(0,Q[k]/16-(S[k]/16)**2))*255;v+=d;if(d>4)big++}T.sort((a,b)=>a-b);return JSON.stringify({flicker:+(v/n).toFixed(3),over4:+(big/n*100).toFixed(2),ms:+T[8].toFixed(0)})})()""")
    await shot(f'{O}_{n}'); print(n,r,flush=True)
V=os.environ.get('V','cl8,cl30,cl200,cl600,pillars,shells,disc,nebula,sunhi,sunlo').split(',')
for v in V:
    if v[:2]=='cl':
        h=float(v[2:]); await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958,lo=-30,la=52;__ef.Clock.t+=((((s-lo-30)%360)+360)%360)/360;__ef.place(la,lo,{h});S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,{-20 if h<20 else -350}));S.snapCamera();return 1}})()"""); await steps(4,1/60); await ef("__ef.settle()")
    elif v[:3]=='sun':
        await ef(f"(()=>{{const W=__ef.WORLDS[10],S=__ef.Ship,V=__ef.THREE.Vector3;const d=new V(.6,.7,.35).normalize();S.pos.copy(W.C).addScaledVector(d,W.R+{200000 if v=='sunhi' else 2500});S.at=W;S.landed=false;S.speed=S.throttle=0;const E=new V(0,0,1).cross(d).normalize();__ef.face(S.pos.clone().addScaledVector(E,{300000 if v=='sunhi' else 1000}).addScaledVector(d,{-650000 if v=='sunhi' else -60}));S.snapCamera();return 1}})()"); await steps(6,1/60)
    else:
        await ef(f"__ef.landfall(__ef.WORLDS.find(w=>w.name=='{v}'),null)"); await steps(4,1/60)
        await ef("(()=>{const S=__ef.Ship,w=S.at,R=w.deepR||w.R;S.speed=S.throttle=0;S.pos.copy(w.C).add(new __ef.V3(0.35,0.55,0.25).multiplyScalar(R));__ef.face(w.C.clone());S.snapCamera()})()"); await steps(3,1e-4)
    await look(v)
