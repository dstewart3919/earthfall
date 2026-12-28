import json
await ef("__ef.warm.then(()=>1)"); await steps(3)
print('uScar',await ef("__ef.here().ground.U.uScar.value"),'craters',await ef("__ef.here().ground.U.uCrH.value.map(v=>v.x).slice(0,3)"))
src=open('test/groundcut.py').read(); j=src[src.index('J="""')+4:src.index('C=[')].strip().strip('"')
await ef("(__ef.place(46,8,30),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await ef("__ef.render()"); await ef(j)
P=['  float frz=0.0;','  if(uBulge.w>1.0){','  if(uBurnt.w>0.0){\n    float kb','  // damage: scorched','  if(sc.b>0.01','  if(sc.r>0.0 && dist','  if(uLvN>0) lavaOver','  if(uIceN>0){\n    // the cold']
o=[];l=0
for r in range(2):
    for p in P:
        k=await ef(f"__cut({json.dumps(p)},'if(uTime>-1.0) return col;\\n')"); t=await ef("__time()"); o.append(f"{p.strip()[:18]!r} {t} (+{t-l}) {'' if k else 'NONE'}"); l=t
    t=await ef("(__cut(null),__time())"); o.append(f'all {t}')
print(o)
