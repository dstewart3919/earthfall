await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("""(()=>{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3;__ef.place(36,-66,900);S.auto=null;S.landed=false;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(p,-800).addScaledVector(E,600));S.snapCamera();S.throttle=1;S.boost=true;S.speed=400;return 1})()""")
for i in range(8):
    await steps(150); print(i,await ef("[__ef.Ship.alt,__ef.Ship.speed,__ef.Ship.heat,__ef.Ship.brake].map(x=>x.toFixed(2)).join()"),flush=True); await shot(f'dn_{i}')
