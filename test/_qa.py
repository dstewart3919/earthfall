D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
async def r(n):
    for i in range(2): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(50)
    await shot(n)
async def strike(i=0):
    await steps(3)
    if i: await ef(f"__ef.raise({i})"); await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)"); await steps(3)
    await ef("__ef.setMode('strike')"); await steps(4); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def view(name,lat=0,lon=0,n=None):
    await ef(f"__ef.view('{name}',{lat},{lon})"); await steps(2,0.001); await ef("__ef.settle()")
    if n: await r(n)
async def fire(w,lat,lon,extra=''): return await ef(f"__ef.here().end.Weapons.{w}({D}({lat},{lon}){extra})")
async def run(sec,dt=1/30): await steps(int(sec/dt),dt)
async def st(): return await ef("JSON.stringify([__ef.here().state.phase,+__ef.here().state.integ.toFixed(3),__ef.here().Deform?__ef.here().Deform.list.length:null])")
async def slice_(lat,lon,ang=20):
    return await ef(f"(()=>{{const E=__ef.here(),q=E.end.slicer,s=(x,y)=>{{const t=Math.tan(__ef.camera.fov*Math.PI/360);return new __ef.V3(x*t*__ef.camera.aspect,y*t,-1).normalize().applyQuaternion(__ef.camera.quaternion)}};return q.start(E.eye,s(-.7,-.35),s(.7,.3))}})()")
HOLDS=['laser','powerful','mega','cryo','arc']
async def pick(w): await ef(f"document.querySelector('#wrow [data-w={w}]').click()")
async def tap(x=195,y=422): await pg.mouse.move(x,y); await pg.mouse.down(); await steps(1,1/30); await pg.mouse.up(); await steps(1,1/30)
async def hold(sec,x=195,y=422,dx=0,dy=0):
    await pg.mouse.move(x,y); await pg.mouse.down(); n=int(sec*30)
    for i in range(n):
        if dx or dy: await pg.mouse.move(x+dx*i/n,y+dy*i/n)
        await steps(1,1/30)
    await pg.mouse.up(); await steps(1,1/30)
async def rebuild(): await ef("__ef.here().end.rebuild()"); await steps(3,1/30)
