# the ship from six sides, and parked: shots/dg0..7.png. OLD=1: the Dagger of v99 (localStorage space-engine-ship = first)
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("(__ef.place(30,10,900),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0.6,1)"); await steps(12); await ef("__ef.render()")
print(await ef("""(()=>{const g=new __ef.V3(),L=[];__ef.front.traverse(o=>{if(o.isMesh&&/Dagger/.test(o.name))L.push([o.name,o.geometry.index.count/3,o.material.name,o.material.side])});return JSON.stringify(L)})()"""))
V=[[.5,.5,-1],[-.9,.35,.7],[0,1,.05],[0,-1,.05],[0,.12,1],[1,.05,0]]
for i,v in enumerate(V):
    await ef(f"""(()=>{{const C=__ef.camera,S=__ef.Ship,c=__ef.front.getObjectByName('Obsidian_Dagger_1')||__ef.front.getObjectByName('Obsidian_Dagger');const m=c.matrixWorld,p=new __ef.V3().setFromMatrixPosition(m),u=new __ef.V3(...{v}).transformDirection(m);window.__cam=[C.position.clone(),C.quaternion.clone()];C.position.copy(p).addScaledVector(u,.115);C.up.set({'0,0,1' if abs(v[1])==1 else '0,1,0'}).transformDirection(m);C.lookAt(p);C.updateMatrixWorld();return 1}})()""")
    await ef("__ef.Post?__ef.render():__ef.render()"); await shot(f'dg{i}')
