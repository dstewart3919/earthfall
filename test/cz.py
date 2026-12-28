# the comet as you meet it: after a jump, pinched in and out, up close, strike view zoomed right in and right out
await steps(3); await ef("__ef.warm.then(()=>1)")
P="cz"
i=await ef("__ef.WORLDS.findIndex(w=>w.name=='comet')"); await ef(f"__ef.raise({i})")
await ef(f"(__ef.Ship.arrive(__ef.WORLDS[{i}]),1)")
for k in range(5): await steps(4,1/30); await ef("__ef.settle()"); await pg.wait_for_timeout(500)
await shot(P+'0'); I="(()=>{const S=__ef.Ship,c=__ef.camera,w=S.at;return [w.name,Math.round(S.pos.distanceTo(w.C)),+(w.R).toFixed(0),__ef.state.mode,+(w.end.orbit.dist/6371).toFixed(2),+__ef.state.zoom.toFixed(2)]})()"
print('arrive',await ef(I))
async def wheel(dy,n):
    await pg.mouse.move(195,300)
    for k in range(n): await pg.mouse.wheel(0,dy); await steps(2,1/30)
    await steps(20,1/30)
await wheel(-300,8); await shot(P+'1'); print('flight wheel in',await ef(I)); await wheel(300,5); await shot(P+'2'); print('flight wheel out',await ef(I))
await ef("(__ef.closeMap&&__ef.closeMap(),__ef.setMode('strike'),1)"); await steps(10); await ef("__ef.settle()"); await shot(P+'3'); print('strike',await ef(I))
await wheel(-300,12); await ef("__ef.settle()"); await steps(2); await shot(P+'4'); print('strike in',await ef(I)); await wheel(300,10); await shot(P+'5'); print('strike out',await ef(I)); await wheel(300,20); await shot(P+'6'); print('strike far out',await ef(I))
