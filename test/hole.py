import os
P=os.environ.get('P','h')
async def m(n,s=2.5,k=25):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
    await pg.wait_for_timeout(60); await ef("__ef.mapFrame(0.001)"); await pg.screenshot(path='shots/'+n+'.png')
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500)
await ef("__ef.openMap()"); await m('x',.4,3)
await ef("(()=>{const f=document.getElementById('mapFind');f.value='Sagittarius A*';f.dispatchEvent(new Event('change'))})()"); await m(P+"0",6,40)
await ef("[...document.querySelectorAll('#mapGo button')].pop().click()"); await ef("__ef.Galaxy.choose(null)"); await m(P+'1',6,40); print(await ef("JSON.stringify([__ef.Galaxy.Map.S,__ef.Galaxy.Map.pitch,__ef.Galaxy.CLOSE])"))
async def pit(p,n,y=None,S=None):
    await ef(f"__ef.Galaxy.Map.pitch={p}"+(f";__ef.Galaxy.Map.yaw={y}" if y is not None else '')+(f";__ef.Galaxy.Map.to={S};__ef.Galaxy.Map.hand=true" if S else '')); await m(n,3 if S else .03,30 if S else 1)
await pit(.05,P+'2'); await pit(.6,P+'3'); await pit(1.4,P+'4'); await pit(.12,P+'5',None,7.9); await pit(.12,P+'6',None,9.6); await pit(.2,P+'7',None,11.5)
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.mapFrame(.001);g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[3])})()"
await pit(.2,P+'x',None,8.67); print('hole frame',await ef(T),'ms')
