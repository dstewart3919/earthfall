import os, json
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
P=os.environ.get('P','j'); H="__ef.WORLDS[24]"
await steps(3); print(await ef(f"{H}.name+' '+{H}.R")); await ef("(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"); await steps(5)
await ef(f"__ef.go('jump',{H})")
for i in range(60):
    await steps(20,1/30)
    if not await ef("__ef.Jump.on||!!__ef.Jump.wait"): break
print('arrived', i, await ef("JSON.stringify([__ef.Ship.at.name,__ef.Ship.pos.clone().sub(__ef.Ship.at.C).length()/(__ef.Ship.at.R*0.07),__ef.Ship.speed,document.getElementById('where')?document.getElementById('where').textContent:''])"))
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await steps(30,1/30); await r(P+'0')
async def put(x,y,z,n,look=(0,0,0)):
    await ef(f"(()=>{{const w={H},S=__ef.Ship,k=w.R*0.07;S.pos.copy(w.C).add(new __ef.V3({x},{y},{z}).multiplyScalar(k));__ef.face(w.C.clone().add(new __ef.V3({look[0]},{look[1]},{look[2]}).multiplyScalar(k)));S.speed=0;S.throttle=0;S.snapCamera&&S.snapCamera()}})()")
    await steps(8,1/60); await r(n)
await put(11,2.2,-1.1,P+'1'); await put(7,1.2,0.25,P+'2'); await put(4.2,0.8,1.6,P+'3'); await put(2.6,0.5,0.2,P+'4'); await put(9,0,6,P+'5'); await put(6,0,-0.3,P+'6',(0,6,0))
await put(12,2.4,-1.0,P+'7'); await ef("(__ef.Ship.throttle=1,1)")
for k in range(4):
    await steps(150,1/30); await r(P+str(8+k)); print(k, await ef(f"JSON.stringify([(__ef.Ship.pos.distanceTo({H}.C)/({H}.R*0.07)).toFixed(2),Math.round(__ef.Ship.speed),__ef.Ship.gas.toFixed(2)])"))
print(await ef("JSON.stringify([__ef.Ship.gas,__ef.Ship.regime&&__ef.Ship.regime()])"))
