S="__ef.WORLDS[10]"
P="__ef.renderer.info.programs.map(p=>p.id)"
await ef('__ef.warm.then(()=>1)'); await steps(4); B=[set(await ef(P))]; print('after warm-up',len(B[0]))
async def new(n):
    base=B[0]
    now=await ef("__ef.renderer.info.programs.map(p=>[p.id,p.fragmentShader?__ef.renderer.getContext().getShaderSource(p.fragmentShader).split('void main')[0].slice(-150).replace(/\\s+/g,' '):''])"); a=[q for q in now if q[0] not in base]; base.update(q[0] for q in now); print(n,len(a)); [print('    ',q[1]) for q in a]
await ef("__ef.setMode('strike')"); await steps(3); await shot('q'); await new('orbit')
await ef(f"__ef.look({S})"); await steps(8); await shot('q'); await new('sun'); await ef(f"{S}.end.Weapons.moon({S}.eye.clone().normalize())&&0"); await steps(110,1/30); await shot('q'); await new('hit'); await ef(f"{S}.end.Weapons.throwmars({S}.eye.clone().normalize())&&0"); await steps(150,1/30); await shot('q'); await new('feed')
await ef("__ef.Star.debug.end()"); await steps(300,1/30); await shot('q'); await new('swell'); await steps(200,1/30); await shot('q'); await new('burst'); await steps(300,1/30); await ef("__ef.look(__ef.WORLDS[0])"); await steps(60,1/30); await shot('q'); await new('earth after')
await ef(f"{S}.end.rebuild()"); await ef("__ef.state.integ=.0001"); await ef("__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].eye.clone().normalize(),300,1)")
for k in range(90):
    await steps(8,1/30); await pg.wait_for_timeout(15)
    if await ef("__ef.state.phase")=='gone': break
await steps(20,1/30); await shot('q'); await new('planet burst'); await steps(200,1/30); await shot('q'); await new('wreck')
