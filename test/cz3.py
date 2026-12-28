# zooming at the comet in flight: pulled out to the map and back in, then its tail from far off, then landing and the ground
await steps(3); await ef("__ef.warm.then(()=>1)")
i=await ef("__ef.WORLDS.findIndex(w=>w.name=='comet')"); await ef(f"__ef.raise({i})"); await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}]),1)")
for k in range(5): await steps(4,1/30); await ef("__ef.settle()"); await pg.wait_for_timeout(400)
await shot('ct0'); await pg.mouse.move(195,250)
S="(()=>[__ef.state.mode,__ef.Zoom?+__ef.Zoom.S.toFixed(2):0,__ef.Galaxy&&__ef.Galaxy.Map?[__ef.Galaxy.Map.on,+__ef.Galaxy.Map.S.toFixed(2)]:0,document.getElementById('map').hidden])()"
async def R(n):
    for k in range(n):
        if await ef('__ef.Galaxy.Map.on'): await ef('__ef.mapFrame(1/30)')
        else: await steps(1,1/30); await ef("__ef.Veil.k>0||__ef.Zoom.S>3?(__ef.render(),1):0")
async def pic(n): await ef('__ef.Galaxy.Map.on?__ef.mapFrame(.0001):__ef.render()'); await pg.screenshot(path='shots/'+n+'.png')
async def wh(dy,n):
    for k in range(n): await pg.mouse.wheel(0,dy); await R(3)
    await R(25)
print(await ef(S)); 
for k in range(1,6): await wh(400,6); await pic(f'ct{k}'); print('out',k,await ef(S))
for k in range(6,10): await wh(-500,7); await pic(f'ct{k}'); print('in',k,await ef(S))
