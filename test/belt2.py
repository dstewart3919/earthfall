async def r(n):
    for i in range(5): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
C="__ef.WORLDS[12]"
await ef("document.getElementById('hud').hidden=true"); await ef("__ef.raise(12)"); await ef(f"__ef.place(19.8,-120.7,500,{C})"); await ef(f"__ef.face({C}.C)"); await steps(3); await ef(f"(()=>{{const w={C},s=w.sun,D=180/Math.PI,h=(Math.atan2(s.y,s.x)*D+120.7+720)%360;__ef.Clock.t+=((h-40+360)%360)/360*0.378}})()"); await steps(3); await ef(f"__ef.place(19.8,-120.7,300,{C})"); await ef(f"__ef.face({C}.C)"); await steps(3); await ef('__ef.settle()'); await r('a0')
await ef(f"__ef.place(19.0,-122.6,1.2,{C})"); await ef(f"__ef.face({C}.toWorld(__ef.WORLDS[0].home.clone().set(Math.cos(.3456)*Math.cos(-2.1066),Math.cos(.3456)*Math.sin(-2.1066),Math.sin(.3456)).multiplyScalar(6300),new __ef.V3()))"); await steps(4); await ef('__ef.settle()'); await steps(1); await r('a1')
await ef(f"__ef.Ship.arrive({C},'belt')"); await ef("__ef.step(3);__ef.Ship.aimRock=__ef.Belt.pick(__ef.Ship.pos,__ef.Ship.f,6,40);__ef.Ship.auto='rock'")
for i in range(300):
    await steps(10,1/30)
    if await ef("!!__ef.Ship.rock"): break
print(i); await steps(10); await r('a2')
await ef("__ef.hurl(__ef.WORLDS[0])&&0"); await steps(100,1/30); await r("a3"); await steps(50,1/30); await r("a4")
for i in range(60):
    await steps(10,1/30); await pg.wait_for_timeout(20)
    if await ef("!__ef.Jump.on&&__ef.Ship.at.name=='earth'"): break
await steps(100,1/30); await r('a5'); print(await ef("[__ef.WORLDS[0].state.integ]"))
