S="__ef.WORLDS[10]"
P="__ef.renderer.info.programs.map(p=>p.id)"
await ef('__ef.warm.then(()=>1)'); await steps(4); B=[set(await ef(P))]; print('after warm-up',len(B[0]))
async def new(n):
    base=B[0]
    now=await ef("__ef.renderer.info.programs.map(p=>[p.id,p.fragmentShader?__ef.renderer.getContext().getShaderSource(p.fragmentShader).split('void main')[0].slice(-150).replace(/\\s+/g,' '):''])"); a=[q for q in now if q[0] not in base]; base.update(q[0] for q in now); print(n,len(a)); [print('    ',q[1]) for q in a]

await ef("__ef.place(38.5,-105,4);__ef.Ship.landed=false;__ef.Ship.throttle=1"); await ef("__ef.Ship.speed=.5*.34"); await steps(3,1/30); await shot('q'); await new('slow')
for i in range(8): await ef("__ef.Ship.speed=1.05*.34"); await steps(1,1/30)
await shot('q'); await new('sonic')
