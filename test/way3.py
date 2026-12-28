exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
# odds and ends of the three: pulling out of the hole, flying in by hand, the cockpit, leaving the sun by jumping, and what a frame costs in there
H="__ef.WORLDS[24]"; S="__ef.WORLDS[10]"
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<3;i++)one();const D=[];for(let i=0;i<9;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[4])})()"""
await steps(3); await ef(f"(__ef.landfall({H},null),1)"); await steps(3,1/30)
async def put(x,y,z): await ef(f"(()=>{{const w={H},S=__ef.Ship,k=w.R*0.07;S.pos.copy(w.C).add(new __ef.V3({x},{y},{z}).multiplyScalar(k));__ef.face(w.C.clone());S.speed=0;S.throttle=0;S.snapCamera()}})()"); await steps(3,1/30)
F="[+__ef.Plunge.Fall.r.toFixed(2),__ef.Plunge.Fall.on,__ef.Plunge.Fall.held,__ef.Ship.auto,__ef.Ship.throttle]"
await put(4,1,-.6); await ef("document.getElementById('bDive').click()"); await steps(90,1/30); print('falling',await ef(F)); await ef("document.getElementById('bDive').click()"); await steps(60,1/30); a=await ef(F); await steps(150,1/30); print('pulled out',a,await ef(F),await ef('__ef.Ship.regime()'))
await put(2.4,.4,-.3); await ef("(__ef.Ship.throttle=1,1)"); await steps(240,1/30); print('by hand',await ef(F))
await put(2.1,.4,-.3); await ef("(__ef.face(__ef.Ship.pos.clone().multiplyScalar(2)),__ef.Ship.throttle=0,1)"); await steps(60,1/30); print('parked close, not falling',await ef(F)); print('frame at the hole',await ef(T)); await put(1.4,.2,-.1); await ef('(__ef.Plunge.begin(__ef.Ship),1)'); await steps(30,1/30); print('falling: frame',await ef(T),await ef(F)); await ef('(__ef.Plunge.Fall.on=__ef.Plunge.Fall.held=false,1)')
await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(6,1/30)
await ef(f"(()=>{{__ef.place(12,40,900,{S});const S=__ef.Ship;S.landed=false;S.auto='dive';S.snapCamera()}})()")
await steps(20*20,1/20); print('in the sun',await ef("[Math.round(__ef.Ship.alt),__ef.Ship.regime()]"),'frame',await ef(T))
await ef("document.getElementById('bView').click()"); await steps(5,1/20); await shot('w300'); await ef("document.getElementById('bView').click()")
await ef("(()=>{__ef.go('jump',__ef.WORLDS[0]);return 1})()")
for i in range(80):
    await steps(20,1/20)
    if await ef("__ef.Ship.at.name=='earth'&&!__ef.Jump.on"): break
print('left the sun by jump',i,await ef("[__ef.Ship.at.name,__ef.Ship.under,__ef.Depths.now.k,Math.round(__ef.Ship.alt)]"),'frame',await ef(T)); await shot('w301')
