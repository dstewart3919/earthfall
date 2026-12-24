import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await pg.wait_for_timeout(1500)
await ef("__ef.place(38.5,-105,4);__ef.Ship.landed=false;__ef.Ship.throttle=0"); await steps(5)
S="[__ef.Zoom.on,+__ef.Zoom.S.toFixed(2),__ef.Galaxy.Map.on,+__ef.Galaxy.Map.S.toFixed(2),__ef.state.mode,document.getElementById('hud').hidden,document.getElementById('map').hidden]"
async def run(n=1,dt=1/30):
    for i in range(n):
        if await ef("__ef.Galaxy.Map.on"): await ef(f"__ef.mapFrame({dt})")
        else: await steps(1,dt); await ef('__ef.render()') if await ef("__ef.Veil.k>0||__ef.Zoom.S>5.2||__ef.state.mode=='strike'") else None
async def pic(n):
    await pg.wait_for_timeout(50); await ef("__ef.Galaxy.Map.on?__ef.mapFrame(.0001):__ef.render()"); await pg.screenshot(path='shots/'+n+'.png'); print(n,await ef(S),flush=True)
async def until(c,m=400):
    for i in range(m):
        await run()
        if await ef(c): return i
    print('never',c,await ef(S))
await ef("__ef.pullBack()"); k=0
for v,n in ((-.2,'z0'),(.6,'z1'),(1.8,'z2'),(3.2,'z3'),(4.2,'z4'),(5.2,'z5')): k+=await until(f"__ef.Zoom.S>={v}") or 0; await pic(n)
k+=await until("__ef.Galaxy.Map.on"); await pic('z6'); await run(4); await pic('z7'); await run(60); await pic('z8'); print('frames to the map',k)
await ef("document.getElementById('mapClose').click()"); print('back in',await until("!__ef.Galaxy.Map.on")); await pic('z9'); await run(5); await pic('za'); print('home in',await until("!__ef.Zoom.on")); await pic('zb')
await ef("__ef.pullBack()"); await until("__ef.Galaxy.Map.on"); await run(40); await ef("__ef.WORLDS[2].raise()"); await ef("(()=>{const f=document.getElementById('mapFind');f.value='Mars';f.dispatchEvent(new Event('change'))})()"); await run(30); await pic('zc'); await ef("__ef.zoomBy(1e6)"); print('mars in',await until("!__ef.Galaxy.Map.on")); await pic('zd'); await run(40); await pic('ze')
await run(60)
for i in range(40): await ef("document.getElementById('c').dispatchEvent(new WheelEvent('wheel',{deltaY:120}))"); await run(1)
print(await ef(S)); await run(20); await pic('zf'); await ef("document.getElementById('mapClose').click()"); print('mars again',await until("!__ef.Galaxy.Map.on")); await run(30); await pic('zg')
