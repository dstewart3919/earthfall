import json
await ef("__ef.warm.then(()=>1)"); await steps(3)
src=open('/home/claude/ef/test/fields.py').read()
async def at(la,lo,al,w=0,dip=-.32):
    await ef(f"(()=>{{__ef.place({la},{lo},{al},__ef.WORLDS[{w}]);const S=__ef.Ship,W=__ef.WORLDS[{w}];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"); await steps(2); await ef("(__ef.settle(),1)"); await steps(2)
fire=lambda b: ef(f"(__ef.Blasters.Blaster.hold({'true' if b else 'false'}),1)")
for w,n in ((1,'moon'),(2,'mars'),(4,'venus'),(3,'mercury')):
    await ef(f"__ef.raise({w})"); await ef(f"(__ef.landfall(__ef.WORLDS[{w}],null),1)"); await steps(2,.001)
    la,lo=json.loads(await ef(f"(()=>{{const W=__ef.WORLDS[{w}],s=W.sun,u=new __ef.V3(0,0,1).cross(s).normalize().multiplyScalar(.9).add(s).normalize();return JSON.stringify([Math.asin(u.z)*57.2958,Math.atan2(u.y,u.x)*57.2958])}})()"))
    await at(la,lo,.6,w); await fire(1); await steps(24,1/30); await fire(0); await steps(16,1/30); await shot('fd_'+n); await steps(200,1/30); await shot('fd_'+n+'2')
await ef("(__ef.landfall(__ef.WORLDS[0],null),1)"); await steps(2,.001); await at(38,-109,.6); await fire(1); await steps(20,1/30); await fire(0); await ef("__ef.here().end.rebuild()"); await steps(20,1/30); await fire(1); await steps(40,1/30); await fire(0); print('after rebuild',await ef("__ef.Ship.at.ground.Fields.list.length"))
