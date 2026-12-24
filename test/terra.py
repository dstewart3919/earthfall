# Mars brought to life, from orbit and from the ground; the Earth frozen and drowned; the Moon given an air
async def see(n): await pg.wait_for_timeout(200); await ef('__ef.settle()'); await steps(1,1/60); await shot(n)
await steps(3)
async def world(i,yaw=None):
    await ef(f"__ef.raise({i})"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look(__ef.WORLDS[{i}])"); await steps(6)
async def grow(s):
    for k in range(int(s*2)): await steps(15,1/30); await pg.wait_for_timeout(60)
await world(2); await ef("document.getElementById('bTerra').click()"); await shot('ta'); await ef("document.querySelector('[data-m=live]').click();document.getElementById('terraClose').click()"); await grow(5); await see('tb'); await grow(14); await see('tc'); print(await ef("JSON.stringify([__ef.WORLDS[2].terra,__ef.WORLDS[2].ground.sea,__ef.WORLDS[2].air.R])"))
await ef("__ef.setMode('flight')"); await ef("__ef.place(-14,-62,8,__ef.WORLDS[2])"); await steps(3); await see('td'); await ef("__ef.place(-6,-28,0.4,__ef.WORLDS[2])"); await steps(3); await see('te')
await ef("__ef.setMode('strike')"); await steps(2); await ef("__ef.look(__ef.WORLDS[0])"); await steps(3); await ef("__ef.Terra.make(__ef.WORLDS[0],'freeze')"); await grow(14); await see('tf'); await ef("__ef.setMode('flight')"); await ef("__ef.place(40.5,-73.2,2)"); await steps(3); await see('tg')
await ef("__ef.setMode('strike')"); await steps(2); await ef("__ef.look(__ef.WORLDS[0])"); await ef("__ef.Terra.make(__ef.WORLDS[0],'undo')"); await ef("__ef.Terra.make(__ef.WORLDS[0],'drown')"); await grow(18); await see('th')
await world(1); await ef("__ef.Terra.make(__ef.WORLDS[1],'live')"); await grow(18); await see('ti'); await ef("__ef.setMode('flight')"); await ef("__ef.place(2,170,3,__ef.WORLDS[1])"); await steps(3); await see('tj')
