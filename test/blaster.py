# the blasters: over land low down, at sea, from orbit, a rock of the belt, ring ice, the sun. S=low,sea,orbit,rock,ice,sun picks. Pictures bl_*
import os
await ef('__ef.warm.then(()=>1)'); await steps(3)
S=os.environ.get('S','low,sea,orbit,moon').split(',')
fly="__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0"
async def look(lat,lon,alt,dip,w=0):
    await ef(f"""(()=>{{__ef.place({lat},{lon},{alt},__ef.WORLDS[{w}]);const S=__ef.Ship,W=__ef.WORLDS[{w}];{fly.replace(',',';')};const u=S.pos.clone().sub(W.C).normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();return 1}})()"""); await steps(2); await ef("(__ef.settle(),1)"); await steps(2)
async def shoot(n,secs,every,after=1.0):
    await ef("(__ef.Blasters.Blaster.hold(true),1)"); t=0;k=0
    while t<secs:
        await steps(1,1/30); t+=1/30
        if k<len(every) and t>=every[k]: await shot(f'bl_{n}{k}'); k+=1
    r=await ef("JSON.stringify([__ef.Blasters.Blaster.locked,__ef.Blasters.debug.bolts.length,__ef.Blasters.debug.target()&&__ef.Blasters.debug.target().d,__ef.Ship.at.Deform?__ef.Ship.at.Deform.list.length:0,__ef.Ship.at.state.integ])")
    await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(int(after*30),1/30); await ef("(__ef.Ship.at.ground&&__ef.Ship.at.ground.settle&&__ef.Ship.at.ground.settle(),1)"); await shot(f'bl_{n}Z'); print(n,r)
if 'low' in S: await look(38,-109,1.2,-0.35); await shoot('low',2.5,[.2,.5,1.2,2.4])
if 'sea' in S: await look(30,-40,1.0,-0.35); await shoot('sea',1.6,[.4,1.5])
if 'orbit' in S: await look(38,-109,500,-0.9); await shoot('orbit',5,[.6,1.6,4.8],3)
if 'moon' in S: await ef("__ef.raise(1)"); await look(5,20,2.5,-0.4,1); await shoot('moon',3,[.5,2.8])
async def jump(w,spot='null'):
    await ef(f"(__ef.place(20,-60,300),__ef.go('jump',{w},{spot}),1)")
    for k in range(120):
        await steps(10,1/20)
        if await ef("!__ef.Jump.phase&&!__ef.Jump.wait"): break
        await pg.wait_for_timeout(60)
    await steps(20,1/20); await ef("(__ef.Ship.speed=0,__ef.Ship.throttle=0,__ef.Ship.auto=null,1)")
# turn the nose about until the guns have something within reach
SEEK="""(()=>{const S=__ef.Ship,T=__ef.Blasters.debug.target,m=new __ef.THREE.Matrix4(),o=new __ef.V3();let best=null;for(let i=0;i<900;i++){const f=new __ef.V3().randomDirection();S.f.copy(f);const t=T();if(t&&(LIKE)){best=t;break}}if(best)__ef.face(best.at(new __ef.V3()));S.snapCamera();return JSON.stringify([S.at.name,+S.alt.toFixed(1),best&&[best.d,best.size]])})()"""
if 'rock' in S:
    C="__ef.WORLDS.find(w=>w.name==='ceres')"; await ef(C+".raise().then(()=>1)"); await ef(f"__ef.Ship.arrive({C},'belt')"); await steps(60,1/30); await ef("(__ef.Ship.speed=0,__ef.Ship.throttle=0,1)")
    print(await ef(SEEK.replace('LIKE','t.size>.25&&t.d<14&&t.d>2'))); await steps(2); await shoot('rock',4,[.25,.8,1.6,3.8])
if 'ice' in S:
    await jump("__ef.WORLDS.find(w=>w.name==='saturn')","'rings'"); await ef("(()=>{const S=__ef.Ship,w=S.at,p=w.inw(S.pos.clone().sub(w.C));p.z=.4;p.setLength(w.R0*1.75);S.pos.copy(w.outw(p).add(w.C));S.snapCamera();return 1})()"); await steps(40,1/30)
    print(await ef(SEEK.replace('LIKE','t.size>.05&&t.d<9&&t.d>.6'))); await steps(2); await shoot('ice',3,[.3,.8,1.6])
if 'sun' in S:
    await jump("__ef.WORLDS.find(w=>w.star)")
    await ef("""(()=>{const S=__ef.Ship,W=S.at,u=S.pos.clone().sub(W.C).normalize();S.pos.copy(W.C).addScaledVector(u,W.R+4000);const f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,-.7).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.snapCamera();return 1})()"""); await steps(3); await shoot('sun',4,[.6,2,3.8])
if 'fps' in S:
    await look(23,10,1.2,-0.35)
    print(await ef("""(()=>{const T=[];for(const on of [0,1,0,1]){__ef.Blasters.Blaster.hold(!!on);const a=[];for(let i=0;i<40;i++){const t=performance.now();__ef.step(1,1/30);a.push(performance.now()-t)}a.sort((x,y)=>x-y);T.push([on,'script ms: middle',+a[20].toFixed(2),'worst',+a[39].toFixed(1)])}__ef.Blasters.Blaster.hold(false);return JSON.stringify(T)})()"""))
if 'strafe' in S:  # flying low with the trigger held: how many holes, how long a frame's script takes
    await look(38,-109,1.0,-0.25); await ef("(__ef.Ship.throttle=.6,__ef.Blasters.Blaster.hold(true),1)")
    for k in range(6):
        await ef("(__ef.Ship.stick.y=0,1)"); await steps(30,1/30)
        print('strafe',await ef("JSON.stringify([__ef.Ship.alt.toFixed(2),__ef.Ship.speed.toFixed(2),__ef.Blasters.Blaster.locked,__ef.WORLDS[0].Deform.list.length,__ef.WORLDS[0].end.blast.count])"))
        if k in (1,5): await shot(f'bl_strafe{k}')
    await ef("(__ef.Blasters.Blaster.hold(false),1)")
if 'jup' in S:
    await ef("__ef.WORLDS.find(w=>w.name==='jupiter').raise().then(()=>1)"); i=await ef("__ef.WORLDS.findIndex(w=>w.name==='jupiter')"); await look(10,20,60,-0.5,i); await shoot('jup',2.5,[.5,2.4])
if 'gone' in S:
    await look(38,-109,9000,-1.4); await ef("(__ef.WORLDS[0].end.blowUp?__ef.WORLDS[0].end.blowUp():0,1)")
    for k in range(30): await steps(20,1/20)
    await ef("(__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"); print(await ef(SEEK.replace('LIKE','t.d>50'))); await steps(2); await shoot('gone',3,[.5,2.8])
