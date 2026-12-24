async def r(n):
    for i in range(3): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(60)
    await shot(n)
await steps(3); await ef("__ef.setMode('strike')"); await steps(6); await ef("__ef.settle()"); await ef("document.getElementById('tip').style.display='none'")
print(await ef("(()=>{const E=__ef.WORLDS[0],q=E.end.slicer,s=(x,y)=>{const t=Math.tan(__ef.camera.fov*Math.PI/360);return new __ef.V3(x*t*__ef.camera.aspect,y*t,-1).normalize().applyQuaternion(__ef.camera.quaternion)};return q.start(E.eye,s(-.7,-.35),s(.7,.3))})()"))
await steps(18,1/30); await r('k0'); await steps(24,1/30); await r('k1'); await steps(45,1/30); await r('k2'); await steps(60,1/30); await ef("__ef.settle()"); await r('k3'); await steps(90,1/30); await r('k4'); await steps(105,1/30); print(await ef("[__ef.state.phase,__ef.WORLDS[0].cut&&__ef.WORLDS[0].cut.cutting.x]")); await r('k5')
for i in range(80):
    await steps(1,1/30)
    if await ef("__ef.state.phase")!='cut': break
await steps(8,1/30); await r('k6'); await steps(60,1/30); await ef("__ef.settle()"); await r('k7'); await steps(400,1/30); await ef("__ef.settle()"); await r('k8'); print(await ef("[__ef.state.phase,__ef.state.integ,__ef.state.atmoK]"))
