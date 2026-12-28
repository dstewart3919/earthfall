await steps(5)
T="((n)=>{const r=__ef.renderer,g=r.getContext(),px=new Uint8Array(4);let a=[];for(let i=0;i<n;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[1])})(4)"
async def go(n):
    await ef(T); base=await ef(T); out=[f'all {base}']
    for nm in ('__ef.Wx.group','__ef.Wx.hull','__ef.Belt.grain','__ef.Comet.group'):
        v=await ef(f"(()=>{{const o={nm};const v=o.visible;o.visible=false;return v}})()"); t=await ef(T); await ef(f"{nm}.visible={str(v).lower()}"); out.append(f'{nm[5:]} off {t}')
    print(n,out, await ef("__ef.sunPos.clone().normalize().dot(__ef.eye.clone().normalize()).toFixed(2)"))
await go('ground')
await ef("__ef.timeTo('noon')"); await steps(250); await go('ground noon')
await ef("__ef.setMode('strike')"); await steps(5); await ef("__ef.settle()"); await go('orbit')
