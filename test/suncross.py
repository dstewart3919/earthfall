S="__ef.WORLDS[10]"
await steps(3); await ef(f"(__ef.landfall({S},null),__ef.Ship.arrive({S}),1)"); await steps(6,1/30)
await ef(f"(()=>{{const S=__ef.Ship,w={S};__ef.place(12,40,5000,w);S.landed=false;S.speed=100;const u=S.pos.clone().sub(w.C).normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,-1000));S.throttle=1;S.snapCamera()}})()")
n=0; want=[2500,1200,700,400,150,-100,-600,-2500]
for i in range(700):
    await steps(1,1/30); a=await ef("__ef.Ship.alt")
    if n<len(want) and a<want[n]: await ef("__ef.render()"); await shot(f'sx{n:02d}'); print(n,round(a),round(i/30,1),await ef("+__ef.Depths.now.k.toFixed(2)")); n+=1
    if n==len(want): break
