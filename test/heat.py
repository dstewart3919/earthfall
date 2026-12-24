import numpy as np
from PIL import Image
S="__ef.WORLDS[10]"
await steps(3); await pg.wait_for_timeout(2500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')")
async def pair(n):  # the same moment without and with
    await ef("window.HN=__ef.fx.noHeat=1"); await shot(n+'a'); await ef("__ef.fx.noHeat=0"); await shot(n+'b'); print(n,await ef("[__ef.Post.uF.uHwN.value,...__ef.Post.uF.uHw.value[0].toArray().map(v=>+v.toFixed(3))]"))
async def boom(i,n):
    w=f"__ef.WORLDS[{i}]"; await ef(f"__ef.raise({i})"); await ef(f"__ef.look({w})"); await steps(10,1/30); await ef(f"{w}.state.integ=.0001"); await ef(f"{w}.end.impactAt({w}.eye.clone().normalize(),300,1)")
    for k in range(80):
        await steps(8,1/30); await pg.wait_for_timeout(15)
        if await ef(f"{w}.state.phase")=='gone': break
    await steps(25,1/30); await pair(n); await steps(200,1/30); await pair(n+'2')
await boom(0,'e'); await boom(1,'o')
await ef(f"__ef.look({S})"); await steps(10); await ef("__ef.Star.debug.end()"); await steps(300,1/30); await pair('s'); await steps(200,1/30); await pair('t')
