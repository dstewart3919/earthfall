import json, os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
# what a frame costs low over each kind of world (draw time, waiting for the graphics work to end). For comparing two builds
await ef("__ef.warm.then(()=>1)")
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<5;i++)one();const D=[];for(let i=0;i<21;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[10])})()"""
for wi in [0,1,2,4,5]:
    W=f"__ef.WORLDS[{wi}]"; await ef(f"__ef.raise({wi}).then(()=>1)"); await pg.wait_for_timeout(1500)
    v=await ef(f"(()=>{{const s={W}.sun.clone();return [Math.asin(s.z/s.length())*57.3,Math.atan2(s.y,s.x)*57.3]}})()"); LA=v[0]*0.5+12; LO=v[1]+(30 if wi else 100)
    out=[]
    for alt in (1.2,300):
        await ef(f"__ef.place({LA},{LO},{alt},{W})"); await ef(f"(()=>{{const S=__ef.Ship,w={W},u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,-260));S.landed=false;S.throttle=0}})()")
        for k in range(5): await steps(5,0.0005); await ef("__ef.settle()"); await pg.wait_for_timeout(500)
        out.append(await ef(T))
    print(await ef(f"{W}.name"),'low',out[0],'ms   300 km up',out[1],'ms')
