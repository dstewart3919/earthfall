async def r(n):
    for i in range(3): await steps(1,0.001); await ef("__ef.render()"); await pg.wait_for_timeout(60)
    await shot(n)
CUT="(w,a)=>{const E=__ef.WORLDS[w],q=E.end.slicer,s=(x,y)=>{const t=Math.tan(__ef.camera.fov*Math.PI/360);return new __ef.V3(x*t*__ef.camera.aspect,y*t,-1).normalize().applyQuaternion(__ef.camera.quaternion)};return q.start(E.eye,s(...a.slice(0,2)),s(...a.slice(2)))}"
await steps(3); await ef("__ef.setMode('strike')"); await steps(6); await ef("__ef.settle()"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for w,a,n in [(1,[-.7,-.2,.7,.2],'m'),(6,[-.1,-.7,.1,.7],'j'),(12,[-.1,-.7,.1,.7],'c')]:
    if w: await ef(f"__ef.raise({w})"); await ef(f"__ef.look(__ef.WORLDS[{w}])"); await steps(20,1/30); await ef("__ef.settle()")
    print(w, await ef(f"({CUT})({w},{a})")); await steps(50,1/30); await r(n+'0'); await steps(120,1/30); await ef("__ef.settle()"); await r(n+'1')
    if w:
        for i in range(260):
            await steps(1,1/30)
            if await ef("__ef.state.phase")!='cut': break
        await steps(330,1/30); await ef("__ef.settle()"); print(await ef(f'[__ef.WORLDS[{w}].state.phase,__ef.WORLDS[{w}].state.integ]')); await r(n+'2')
