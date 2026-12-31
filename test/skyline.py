import os
exec(open(os.path.join(ROOT,'test','seaalt.py')).read().split('for i,a in')[0].replace('await ','0;') if 0 else '')
await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
await ef("(()=>{const W=__ef.WORLDS[0];__ef.place(16,-62,40,W);const S=__ef.Ship,V=__ef.V3;S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new V(0,0,1).cross(u).normalize(),f=e.addScaledVector(u,-.3).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.snapCamera();return 1})()"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(5)
print(await ef("Object.keys(__ef).join(' ')"))
await shot('sk_0')
U=await ef("(()=>{const P=__ef.post||__ef.Post||__ef.fx;const A=window.__A=(P.air().uniforms);return Object.keys(A).filter(k=>typeof A[k].value=='number').map(k=>k+'='+A[k].value).join(' ')})()"); print(U)
for i,(k,v) in enumerate((('uClouds',0),('uOz',0),('uFired',0),('uHalf',0))):
    await ef(f"(()=>{{const d=Object.getOwnPropertyDescriptor(__A,'{k}');__A.{k}={{get value(){{return {v}}},set value(x){{}}}};return 1}})()"); await shot(f'sk_{i+1}')
for i,(n,f) in enumerate((('front','(()=>{__ef.front.visible=false;return 1})()'),('aur','(()=>{const n=[];__ef.world.traverse(o=>{if((o.isMesh||o.isPoints)&&o.visible)n.push((o.name||o.material.type||o.type)+":"+(o.material.fragmentShader||"").length+":"+o.renderOrder)});return n.slice(0,60).join(" ")})()'))):
    print(await ef(f)); await shot(f'sl_{i}')
n=int(await ef("(()=>{window.__L=[];__ef.world.traverse(o=>{if((o.isMesh||o.isPoints)&&o.visible&&o.material.fragmentShader&&!(o.material.fragmentShader.length>60000))__L.push(o)});return __L.length})()")); print(n)

await shot('sm_all')
import subprocess
from PIL import Image, ImageChops
def im(n): return Image.open(os.path.join('.','shots',n+'.png')).convert('RGB').crop((0,0,390,330))
base=im('sm_all')
for k in range(n):
    d=await ef(f"(()=>{{const o=__L[{k}];o.visible=false;return (o.name||'')+' '+o.renderOrder+' '+o.material.fragmentShader.slice(0,240).replace(/\\s+/g,' ')}})()"); await shot('sm_x'); await ef(f"(()=>{{__L[{k}].visible=true;return 1}})()")
    e=sum(ImageChops.difference(base,im('sm_x')).resize((1,1),Image.BOX).getpixel((0,0)))
    if e>0: print(k,e,d)
