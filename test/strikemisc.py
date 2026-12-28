# a beam on a shield, a slice, and a beam on the pieces of a broken world
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await strike(0); await ef("__ef.warm.then(()=>1)"); await view('over',20,-100)
await ef("__ef.here().end.Weapons.shield()"); await steps(15,1/30); await pick('mega'); await hold(1.2); await pg.mouse.move(195,422); await pg.mouse.down(); await steps(8,1/30); await shot('sm0'); await pg.mouse.up(); await steps(1,1/30); print('shield',await st())
await rebuild(); await view('over',20,-100); await slice_(20,-100); await steps(30,1/30); await shot('sm1'); await steps(420,1/30); print('slice',await st())
await rebuild(); await view('over',20,-100); await ef("__ef.here().state.integ=1e-6;__ef.fire('asteroid')"); 
for i in range(40):
    await steps(30,1/30)
    if await ef("__ef.here().state.phase")=='gone': break
await steps(60,1/30); print('gone',await st()); await pick('powerful'); await pg.mouse.move(195,422); await pg.mouse.down(); await steps(40,1/30); await shot('sm2'); await pg.mouse.up(); await steps(20,1/30); await shot('sm3'); print('pieces',await ef("JSON.stringify(__ef.here().end.stats())"))
