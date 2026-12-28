import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
names=os.environ.get('WS','pillars,disc,jets,shells,cloud,dwarf,beyond,pulsar').split(',')
for n in names:
    i=await ef(f"__ef.WORLDS.findIndex(w=>w.name=='{n}')"); await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)"); await steps(6,1/30); await r(n+'0')
    await ef("(()=>{const S=__ef.Ship,w=S.at;S.pos.copy(w.C).addScaledVector(S.pos.clone().sub(w.C),0.55);S.snapCamera()})()"); await steps(4,1/30); await r(n+'1')
    await ef("(()=>{const S=__ef.Ship,w=S.at,R=w.deepR||w.R;S.pos.copy(w.C).add(new __ef.V3(0.18,0.30,0.12).multiplyScalar(R));S.snapCamera()})()"); await steps(4,1/30); await r(n+'2')
    print(n, await ef("[document.getElementById('regime').textContent, __ef.Ship.at.name]"))
