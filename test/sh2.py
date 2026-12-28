exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
# the window that follows the camera: it must look the same after sliding away and back as it did before, and after a level change and back
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.setMode('strike')"); await steps(4)
async def v(lat,lon,n,kind='close'):
    await view(kind,lat,lon)
    for k in range(6): await steps(8,0.0005); await pg.wait_for_timeout(900)
    await steps(40,0.0005); await r(n); print(n, await ef("JSON.stringify(__ef.Sharp.info)"))
sv=await ef("(()=>{const s=__ef.here().sun.clone();return [Math.asin(s.z/s.length())*57.3,Math.atan2(s.y,s.x)*57.3]})()"); LA=sv[0]*0.6+8; LO=sv[1]+25; print('sun side',LA,LO)
await v(LA,LO,'k0'); await v(LA,LO+47,'k1'); await v(LA+25,LO+47,'k2'); await v(LA,LO,'k3')
await v(LA,LO,'k4','wide'); await v(LA,LO,'k5')
await ef("__ef.state.sharp=false"); await steps(60,0.0005); await r('k6')
