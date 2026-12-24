async def m(n,s=2.5,k=25):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
    await pg.wait_for_timeout(60); await ef("__ef.mapFrame(0.001)"); await pg.screenshot(path='shots/'+n+'.png')
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500)
await ef("document.getElementById('bWorld').click()"); await steps(1)
await ef("document.getElementById('destMap').click()"); await m('x',.4,3)
await ef("document.querySelector('[data-s=\"18.0\"]').click()"); await m('b0',5)
async def pit(p,n,y=None):
    await ef(f"__ef.Galaxy.Map.pitch={p}"+(f";__ef.Galaxy.Map.yaw={y}" if y is not None else '')); await m(n,.03,1)
await pit(1.45,'b1'); await pit(.35,'b2'); await pit(.0,'b3'); await pit(.12,'b4',2.2)
await ef("(()=>{const f=document.getElementById('mapFind');f.value='Sagittarius A*';f.dispatchEvent(new Event('change'))})()"); await m("b5",6,40); await ef("__ef.Galaxy.choose(null)"); await pit(.05,'b6'); await pit(1.2,'b7'); await ef("__ef.Galaxy.view(12)"); await m('b8',4)
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.mapFrame(.001);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[3])})()"
await ef(f"__ef.Galaxy.view(__ef.Galaxy.CLOSE)"); await m('x',4); print('hole',await ef(T),'ms'); await ef("document.querySelector('[data-s=\"18.0\"]').click()"); await m('x',5); print('galaxy',await ef(T),'ms')
await ef("document.querySelector('[data-s=\"14.2\"]').click()"); await m('b9',5); print('near stars',await ef(T),'ms')
