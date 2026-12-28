async def m(s=3,k=30):
    for i in range(k): await ef(f"__ef.mapFrame({s/k})")
await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500); await ef("__ef.openMap()"); await m(.4,6)
G="__ef.Galaxy"
await ef("(()=>{const f=document.getElementById('mapFind');f.value='55 Cancri';f.dispatchEvent(new Event('change'))})()"); await m()
await ef("[...document.querySelectorAll('#mapGo button')].pop().click()"); await m(5,50)
print(await ef(f"JSON.stringify({G}.debug.things.filter(t=>t.kind==='exo').map(t=>[t.name,Math.round(t.x),Math.round(t.y),t.shown,Math.round(t.lab)]))"))
print(await ef(f"(()=>{{const t={G}.debug.things.find(t=>t.kind==='exo'&&t.which==='gas'),h={G}.hit(t.x+3,t.y+2);{G}.choose(h);return JSON.stringify([h&&h.name,document.getElementById('mapName').textContent,document.getElementById('mapNote').textContent,[...document.querySelectorAll('#mapGo button')].map(b=>b.textContent)])}})()"))
await m(1,10); await pg.screenshot(path='shots/et.png')
await ef("document.querySelector('#mapGo button').click()"); await steps(30,1/30)
print(await ef("JSON.stringify([__ef.Jump.on,!!__ef.Jump.wait,__ef.Jump.wait&&__ef.Jump.wait.name,__ef.Galaxy.Map.on])"))
