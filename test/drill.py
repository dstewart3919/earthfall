# the drill beam in strike view: middle (meets the core), half way out, near the edge, the sea, the far side, the Moon, a giant. S picks, P prefix
import os
await ef('__ef.warm.then(()=>1)'); await steps(3)
S=os.environ.get('S','mid,half,edge').split(','); X=os.environ.get('P','dr')
PK="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
FR="(function(x,y){const d="+PK+"(x,y);if(d)__ef.fire('drill',d);window.hit0=d&&d.clone();return !!d})"
I="JSON.stringify({tubes:__ef.here().Deform.tunnels.length,holes:__ef.here().Deform.list.length,cut:Math.round(__ef.here().Deform.maxCut),i:+__ef.here().state.integ.toFixed(3)})"
await ef("__ef.setMode('strike')")
async def cam(yaw,pitch,dist): await ef(f"__ef.Destroy.orbit.yaw={yaw};__ef.Destroy.orbit.pitch={pitch};__ef.Destroy.orbit.dist=6371*{dist}"); await steps(4); await ef('__ef.settle()'); await steps(1)
async def go(n,x,y,yaw=-1.75,pitch=.35):
    await ef("(__ef.here().end.rebuild(),1)"); await cam(yaw,pitch,2.9)
    print(n,await ef(FR+f"({x},{y})")); await steps(39,1/30); await shot(f'{X}_{n}0'); await steps(12,1/30); await shot(f'{X}_{n}1'); await steps(30,1/30); await shot(f'{X}_{n}2'); await steps(200,1/30); await ef('__ef.settle()'); await steps(2); await shot(f'{X}_{n}3')
    await cam(yaw,pitch,1.7); await shot(f'{X}_{n}4')
    await cam(yaw+.7,pitch+.2,2.2); await shot(f'{X}_{n}5'); print(n,await ef(I))
if 'mid' in S: await go('mid',.08,.02)
if 'half' in S: await go('half',.55,.08)
if 'edge' in S: await go('edge',.6,.06)
if 'sea' in S: await go('sea',.1,.0,2.6,0)
if 'twice' in S:
    await cam(-1.75,.35,2.9)
    for k in range(4): await ef(FR+"(.4,.1)"); await steps(110,1/30)
    await ef('__ef.settle()'); await steps(2); await shot(f'{X}_twice3'); print('twice',await ef(I))
async def ui(): await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def look(n,lat,lon): await ef(f"(__ef.view('{n}',{lat},{lon}),1)"); await steps(4); await ef('__ef.settle()'); await steps(1)
LL="(k=>{const w=__ef.here(),l=w.Deform.list.filter(c=>c.gouge),c=k?l[l.length-1]:l[0];return [Math.asin(c.z)*57.3,Math.atan2(c.y,c.x)*57.3]})"
async def land(n,lat,lon,x,y,times=1,wait=420):
    await ef("(__ef.here().end.rebuild(),1)"); await ui(); await look('over',lat,lon)
    for k in range(times): print(n,await ef(FR+f"({x},{y})")); await steps(62,1/30); (await shot(f'{X}_{n}0')); await steps(30,1/30)
    await steps(wait,1/30); await ef('__ef.settle()'); await steps(2); await shot(f'{X}_{n}1')
    a=await ef(LL+"(0)"); b=await ef(LL+"(1)")
    await look('near',*a); await shot(f'{X}_{n}2'); await look('side',*a); await shot(f'{X}_{n}3'); await look('over',*b); await shot(f'{X}_{n}4'); await look('near',*b); await shot(f'{X}_{n}5'); print(n,a,b,await ef(I))
    await look('close',*a); await steps(700,1/30); await ef('__ef.settle()'); await steps(2); await shot(f'{X}_{n}6')
if 'lmid' in S: await land('lmid',36,-100,.03,.03)
if 'lhalf' in S: await land('lhalf',15,-100,.0,.27)
if 'ledge' in S: await land('ledge',2,-104,.0,.405)
if 'lmany' in S: await land('lmany',36,-100,.03,.03,5)
if 'moon' in S: await ef("__ef.raise(1)"); await steps(3); await ef("(__ef.setMode('flight'),__ef.place(5,20,3000,__ef.WORLDS[1]),1)"); await steps(3); await ef("__ef.setMode('strike')"); await ef("(__ef.look(__ef.WORLDS[1]),1)"); await steps(60); print(await ef("__ef.here().name")); await land('moon',5,-60,.12,.06)
if 'jup' in S:
    J=await ef("__ef.WORLDS.findIndex(w=>w.name==='jupiter')"); await ef(f"__ef.raise({J})"); await steps(3); await ef(f"(__ef.setMode('flight'),__ef.place(5,20,30000,__ef.WORLDS[{J}]),1)"); await steps(3); await ef("__ef.setMode('strike')"); await ef(f"(__ef.look(__ef.WORLDS[{J}]),1)"); await steps(60); print(await ef("__ef.here().name")); await ui(); await look('over',5,20)
    print('jup',await ef(FR+"(.3,.1)")); await steps(62,1/30); await shot(f'{X}_jup0'); await steps(40,1/30); await shot(f'{X}_jup1'); print('jup',await ef(I))
if 'fly' in S:  # the ship down the hole
    await look('over',36,-100); await ef(FR+"(.03,.03)"); await steps(300,1/30); await ef('__ef.settle()'); a=await ef("(()=>{const l=__ef.here().Deform.list.filter(c=>c.gouge).sort((p,q)=>q.depth-p.depth)[0];return [Math.asin(l.z)*57.3,Math.atan2(l.y,l.x)*57.3,l.depth]})()"); print(a)
    await ef(f"(()=>{{__ef.setMode('flight');__ef.place({a[0]},{a[1]},300);const S=__ef.Ship;S.landed=false;S.auto=null;__ef.face(S.at.C);S.throttle=1;S.landed=false;return 1}})()")
    for k in range(8): await steps(90,1/30); print(k,await ef("(()=>{const S=__ef.Ship,p=S.pos.clone().sub(S.at.C),l=p.length();return [Math.round(l-6371),Math.round(S.at.ground.groundAt(p.divideScalar(l))),+S.speed.toFixed(1)]})()"))
    await ef('__ef.settle()'); await shot(f'{X}_fly0')
if 'end' in S:  # drilled to death
    await ef("(__ef.place(40,-74,9000),__ef.Ship.landed=false,__ef.setMode('strike'))"); await ui(); await ef("(__ef.here().end.rebuild(),1)")
    await look('over',36,-100)
    for k in range(3): await ef(FR+f"({.03+k*.12},{.03+k*.1})"); await steps(100,1/30)
    await ef("(__ef.here().end.hurt?__ef.here().end.hurt(9):__ef.here().state.integ=0.02,1)"); await ef(FR+"(-.1,.1)")
    for k in range(7): await steps(90,1/30); await shot(f'{X}_end{k}'); print(k,await ef("__ef.here().state.phase"))
