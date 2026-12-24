async def r(n):
    for i in range(4): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(80)
    await shot(n)
await steps(3); await ef("document.getElementById('tip').style.display='none'"); J="__ef.WORLDS[5]"
await ef("__ef.raise(5)"); await ef(f"__ef.Ship.arrive({J})"); await ef(f"__ef.Ship.pos.sub({J}.C).multiplyScalar(4).add({J}.C);__ef.Ship.snapCamera()"); await steps(20); await ef("__ef.settle()"); await r('x0')
await ef(f"__ef.Ship.arrive({J})"); await ef("__ef.Ship.speed=0"); await steps(90,1/30); await ef("__ef.settle()"); await r('x1'); print(await ef("JSON.stringify(__ef.Wx.now)"))
await ef("__ef.Wx.debug.hail()"); await steps(50,1/30); await r('x2')
await ef("__ef.place(20,-60,30000)"); await ef("__ef.face(new __ef.V3())"); await steps(60,1/30); await ef("__ef.settle()"); await r('x3')
S="__ef.WORLDS[10]"; await ef(f"__ef.Ship.arrive({S})"); await ef(f"__ef.Ship.pos.sub({S}.C).multiplyScalar(9).add({S}.C);__ef.Ship.speed=0;__ef.Ship.snapCamera()"); await steps(60,1/30); await r('x4'); print(await ef("JSON.stringify(__ef.Wx.now)"))
await ef("__ef.visit('Betelgeuse','star')"); await steps(20,1/30); await r('x5'); await ef("__ef.visit('Rigel','star')"); await steps(20,1/30); await r('x6')
