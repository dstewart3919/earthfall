# the ground that small craft dig (ground/fields.js), used roughly
import json
await ef("__ef.warm.then(()=>1)"); await steps(3)
async def at(la,lo,al,w=0,dip=-.32):
    await ef(f"(()=>{{__ef.place({la},{lo},{al},__ef.WORLDS[{w}]);const S=__ef.Ship,W=__ef.WORLDS[{w}];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"); await steps(2); await ef("(__ef.settle(),1)"); await steps(2)
fire=lambda b: ef(f"(__ef.Blasters.Blaster.hold({'true' if b else 'false'}),1)")
info=lambda: ef("(()=>{const W=__ef.Ship.at,F=W.ground.Fields,p=__ef.Ship.pos.clone().sub(W.C);return JSON.stringify({w:W.name,squares:F?F.list.map(f=>[+(f.km*1000).toFixed(1),f.craters.length,f.layer]):0,spots:F?F.spots.length:0,record:W.Deform.list.length,ok:isFinite(p.length()),alt:+W.ground.altitude(__ef.Ship.pos).toFixed(4)})})()")
# 1 strafing: twelve places in a row
for i in range(12):
    await at(40+i*.05,-100,.5); await fire(1); await steps(16,1/30); await fire(0); await steps(6,1/30)
await steps(20,1/30); print('strafe',await info())
# go back to the first, which is now a plain crater
await at(40,-100,.5); await steps(30,1/30); print('back at the first',await info()); await shot('fl_back')
# 2 flying while firing
await at(38,-102,.5); await ef("(__ef.Ship.throttle=.4,1)"); await fire(1); await steps(150,1/30); await fire(0); await steps(20,1/30); print('flying',await info()); await shot('fl_fly')
# 3 the hand-over to plain craters, from high up
for al in (3,8,30,200):
    await at(36,-104,al,0,-1.2); await fire(1); await steps(40,1/30); await fire(0); await steps(120,1/30); print('from',al,await info())
# 4 the sea
await at(30,-60,.4); await fire(1); await steps(40,1/30); await fire(0); await steps(60,1/30); print('sea',await info()); await shot('fl_sea')
# 5 other worlds
for w,la,lo,n in ((1,5,20,'moon'),(2,-10,-60,'mars'),(4,0,10,'venus'),(5,10,20,'jupiter'),(9,10,20,'comet')):
    await ef(f"__ef.raise({w})"); await ef(f"(__ef.landfall(__ef.WORLDS[{w}],null),1)"); await steps(2,.001); await at(la,lo,.6 if w not in(5,) else 300,w); await fire(1); await steps(45,1/30); await fire(0); await steps(25,1/30); print(n,await info()); await shot('fl_'+n)
# 6 into the hole and down on its floor
await ef("(__ef.landfall(__ef.WORLDS[0],null),1)"); await steps(2,.001); await at(38,-109,.5); await fire(1); await steps(60,1/30); await fire(0); await steps(150,1/30)
print('hole',await ef("(()=>{const W=__ef.Ship.at,F=W.ground.Fields,c=F.spots[0],V=__ef.V3,u=new V(c.x,c.y,c.z),h=W.ground.groundAt(u),e=u.clone().addScaledVector(new V(0,0,1).cross(u).normalize(),c.r*3/6371).normalize();window.hu=u;return JSON.stringify({r:c.r*1000,floor:+(h*1000).toFixed(1),beside:+(W.ground.groundAt(e)*1000).toFixed(1)})})()"))
await ef("(()=>{const S=__ef.Ship,W=S.at;S.pos.copy(hu).multiplyScalar((6371+W.ground.groundAt(hu)+.12)*W.s).add(W.C);S.speed=0;S.throttle=0;__ef.face(W.C);S.speed=.3;return 1})()"); await steps(120,1/30); print('dived in',await info()); await shot('fl_in')
# 7 the end of the world after small hits, and Rebuild
await at(38,-109,.6); await ef("(__ef.setMode('strike'),__ef.fire('asteroid'),1)"); await steps(200,1/30); print('asteroid after',await info())
await ef("__ef.here().end.rebuild()"); await steps(40,1/30); print('rebuilt',await info(),await ef("__ef.here().ground.pristine")); await shot('fl_re')
await at(38,-109,.6); await fire(1); await steps(20,1/30); await fire(0); await steps(20,1/30); print('again',await info())
