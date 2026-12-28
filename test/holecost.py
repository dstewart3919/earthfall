exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
H="__ef.WORLDS[24]"; await steps(3); await ef("(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"); await steps(5)
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<4;i++)one();const D=[];for(let i=0;i<15;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[7])})()"""
print('earth from 3000 km', await ef(T), 'ms')
await ef(f"__ef.go('jump',{H})")
for i in range(60):
    await steps(20,1/30)
    if not await ef("__ef.Jump.on||!!__ef.Jump.wait"): break
await steps(30,1/30); print('at the hole, 13 radii out', await ef(T), 'ms')
await ef(f"(()=>{{const w={H},S=__ef.Ship,k=w.R*0.07;S.pos.copy(w.C).add(new __ef.V3(4.2,0.8,1.6).multiplyScalar(k));__ef.face(w.C);S.speed=0;S.throttle=0}})()"); await steps(8,1/60); print('4.5 radii out', await ef(T), 'ms')
