import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','u'); S="__ef.WORLDS[10]"
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(10,1/30)
async def at(alt,down,n):
    await ef(f"__ef.place(12,40,{alt},{S})"); await ef(f"(()=>{{const S=__ef.Ship,w={S},u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,{down}));S.landed=false;S.throttle=0.3;S.snapCamera()}})()")
    await steps(20,1/30); await r(n)
await at(620,-260,P+'0'); await at(620,-900,P+'1'); await at(620,-60,P+'2'); await at(3000,-500,P+'3'); await at(20000,-600,P+'4')
await at(620,-260,P+'5'); await steps(45,1/30); await r(P+'6')
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<4;i++)one();const D=[];for(let i=0;i<13;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[6])})()"""
print('frame at 620 km', await ef(T), 'ms')
print(await ef("JSON.stringify([__ef.Ship.at.name,__ef.Ship.alt])"))
