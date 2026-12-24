import numpy as np, io
from PIL import Image
S="__ef.WORLDS[10]"
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[2])})()"
async def seq(n):
    fr=[]
    for i in range(5):
        await steps(15,1/30); await shot(f'{n}{i}'); fr.append(np.asarray(Image.open(f'/home/claude/ef/shots/{n}{i}.png').convert('L').crop((0,330,390,840))).astype(float))
    print(n,'change per half second',[round(float(np.abs(b-a).mean()),1) for a,b in zip(fr,fr[1:])],'over 2 s',round(float(np.abs(fr[4]-fr[0]).mean()),1),'ms',await ef(T))
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(20); await seq('na')
await ef("__ef.setMode('flight')"); await ef(f"__ef.landfall({S})"); await steps(5,1/30)
for h,n in ((60000,'nb'),(2500,'nc')):
    await ef(f"(()=>{{const w={S},u=__ef.Ship.pos.clone().sub(w.C).normalize();__ef.Ship.pos.copy(w.C).addScaledVector(u,695700+{h});__ef.Ship.speed=0;__ef.Ship.throttle=0;__ef.Ship.snapCamera()}})()"); await steps(3,1/30); await seq(n)
