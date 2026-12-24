await steps(3); S="__ef.sunPos"
for i,(d) in enumerate([4.0,2.0,1.15]):
    await ef(f"(()=>{{const S=__ef.Ship,p=__ef.sunPos.clone().normalize();S.landed=false;S.pos.copy(__ef.sunPos).addScaledVector(p,-6.2e4*{d});S.snapCamera();__ef.face(__ef.sunPos)}})()"); await steps(2); await ef(f"__ef.face(__ef.sunPos)"); await steps(20); await shot('o%d'%i)
