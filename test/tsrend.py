# the end of a world and a jump, put together from smaller frames: anything that trails or flickers?
import os
O=os.environ.get('OUT','te')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("(__ef.setMode('strike'),1)"); await steps(30)
async def run(n,dt,every=1):
    for k in range(n): await ef(f"(__ef.step(1,{dt}),{'1' if k%every else '__ef.render()'},1)")
await ef("(__ef.fire('asteroid'),1)"); await run(150,1/30,2); await shot(f'{O}_0')
await ef("(__ef.fire('laser'),1)"); await run(60,1/30,2); await shot(f'{O}_1')
await ef("(__ef.fire('cracker'),1)")
n=2
for k in range(14):
    await run(90,1/20,3); await run(6,1/60); p=await ef("__ef.WORLDS[0].state.phase")
    if k%2==0 or p!='alive': await shot(f'{O}_{n}'); print(n,k,p,flush=True); n+=1
    if n>9: break
