# what is drawn for nothing: time of the main scene, with the sky, with the patches in another order, and how often a pixel is covered
import json, os
await ef("__ef.warm.then(()=>1)"); await steps(3)
T="""(async(n)=>{const g=__ef.renderer.getContext(),px=new Uint8Array(4),D=[];for(let i=0;i<n+2;i++){__ef.step(1,0.0005);const a=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px);if(i>1)D.push(performance.now()-a);await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[D.length>>2]*10)/10})(9)"""
SKY="__ef.world.children.find(o=>o.renderOrder===-10)"
INFO="""(()=>{const w=__ef.world,o=[];w.traverseVisible(m=>{if(m.isMesh||m.isPoints){const a=m.material;if(a&&!Array.isArray(a)&&!a.transparent&&a.depthWrite===false)o.push([m.renderOrder,a.type,a.depthTest])}});return JSON.stringify(o)})()"""
async def m(n):
    a=await ef(T); await ef(SKY+".visible=false"); b=await ef(T); await ef(SKY+".visible=true")
    await ef("(__ef.renderer.sortObjects=false,1)"); c=await ef(T); await ef("(__ef.renderer.sortObjects=true,1)"); print(f"{n:9s} frame {a}  no sky {b}  unsorted {c}", await ef(INFO))
print('patch positions', await ef("JSON.stringify(__ef.here().ground.group.children.slice(0,5).map(c=>c.position.toArray().map(Math.round)))"))
for n,la,lo,h in (('low',40.7,-74,0.6),('30 km',40.7,-74,30),('orbit',40.7,-74,900),('high',0,0,9000)):
    await ef(f"(__ef.place({la},{lo},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3,0.001); await ef("__ef.settle()"); await steps(1,0.001); await m(n)
await ef("(__ef.setMode('strike'),1)"); await steps(4); await m('strike')
await ef("(__ef.fire('asteroid'),1)"); await steps(120,1/30); await m('burning')
