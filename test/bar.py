await ef('__ef.warm.then(()=>1)'); await steps(3)
await ef("(()=>{window.N=[];const f=__ef.Sound.sonic;__ef.Sound.sonic=(...a)=>{N.push(+(__ef.Ship.speed/.34).toFixed(2));return f(...a)}})()")
await ef("__ef.place(38.5,-105,4)"); await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,60));S.landed=false;S.throttle=0})()")
for m in [.5,.9,1.02,.99,1.01,.97,1.03,2,1.01,.9,.5,.5]:
    for i in range(12): await ef(f"__ef.Ship.speed={m}*.34"); await steps(1,1/30)
print('sea', await ef("JSON.stringify(N)"),'want 2')
await ef("N.length=0;__ef.place(38.5,-105,300);__ef.Ship.landed=false")
for m in [.5,1.2,.5]:
    for i in range(8): await ef(f"__ef.Ship.speed={m}*.34"); await steps(1,1/30)
print('space', await ef("JSON.stringify(N)"),'want 0')
await ef("__ef.landfall(__ef.WORLDS[1])"); await steps(5)
for m in [.5,1.2,.5]:
    for i in range(8): await ef(f"__ef.Ship.speed={m}*.34"); await steps(1,1/30)
print('moon', await ef("JSON.stringify(N)"),'want 0')
await ef("__ef.Ship.at===__ef.WORLDS[1]"); await ef("__ef.place(38.5,-105,4);__ef.Ship.landed=false;__ef.Ship.inside=true")
for i in range(15): await ef("__ef.Ship.speed=1.05*.34"); await steps(1,1/30)
await shot('bi')
