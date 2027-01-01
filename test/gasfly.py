import os
O=os.environ.get('OUT','gf')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for v in ['pillars','shells','nebula']:
    await ef(f"__ef.landfall(__ef.WORLDS.find(w=>w.name=='{v}'),null)"); await steps(4,1/60)
    await ef("(()=>{const S=__ef.Ship,w=S.at,R=w.deepR||w.R;S.auto=null;S.pos.copy(w.C).add(new __ef.V3(0.35,0.55,0.25).multiplyScalar(R));__ef.face(w.C.clone());S.snapCamera();S.throttle=.7;S.speed=R*.05})()")
    for k in range(30): await steps(1,1/60); await ef("(__ef.render(),1)")
    await shot(f'{O}_{v}')
