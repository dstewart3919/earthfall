async def r(n):
    for i in range(3): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(60)
    await shot(n)
E0="__ef.WORLDS[0]"
await steps(5); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.landfall()") if False else None
print(await ef("[__ef.Ship.alt,__ef.Ship.at.name]")); await ef("__ef.settle()"); await r('s0')
# cut 300 km from where the ship stands, edge to edge
print(await ef(f"(()=>{{const E={E0},p=E.toLocal(__ef.Ship.pos,new __ef.V3()),u=p.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().multiplyScalar(-.05).add(e).normalize();const from=u.clone().multiplyScalar(6371*3),a=new __ef.V3().crossVectors(n,u).normalize();const t=n.clone().multiplyScalar(0);/* plane through eye and the axis */const N=e.clone().addScaledVector(u,-.02).normalize();const d1=u.clone().negate().addScaledVector(new __ef.V3().crossVectors(N,u),.2);const N2=N;const g=v=>v.clone().addScaledVector(N2,-v.dot(N2)).normalize();window.fr=from;return E.end.slicer.start(from,E.outw(g(d1),new __ef.V3()),E.outw(g(u.clone().negate().addScaledVector(new __ef.V3().crossVectors(N,u),-.2)),new __ef.V3()))}})()"))
for k,n in enumerate([20,30,60,80,80,60]):
    await steps(n,1/30); await ef("__ef.settle()"); print(await ef(f"[{E0}.cut&&{E0}.cut.cutting.eye&&{E0}.cut.cutting.eye.toArray(),__ef.Ship.alt,{E0}.altitude(__ef.Ship.pos),__ef.state.phase,{E0}.toLocal(__ef.Ship.pos,new __ef.V3()).length()]")); await r('s%d'%(k+1))
for i in range(200):
    await steps(1,1/30)
    if await ef("__ef.state.phase")!='cut': break
await steps(60,1/30); await ef("__ef.settle()"); print(await ef(f"[__ef.Ship.alt,__ef.state.phase,{E0}.toLocal(__ef.Ship.pos,new __ef.V3()).length()]")); await r('s7')
