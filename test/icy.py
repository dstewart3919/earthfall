# frozen ground close up: a frozen sea, frozen land, and the cold beam's track. P prefix
import os
P=os.environ.get('P','i_'); await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("(__ef.front.visible=false,1)")
async def look(la,lo,h,n):
    await ef(f"(()=>{{const W=__ef.WORLDS[0];__ef.place({la},{lo},{h},W);const S=__ef.Ship,u=S.pos.clone().sub(W.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,-0.32).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();return 1}})()"); await steps(1,0.0001); await ef("__ef.settle()"); await steps(2,0.0001); await ef("(__ef.front.visible=false,1)"); await shot(P+n)
D="(()=>{const s=__ef.WORLDS[0].sun;return [Math.asin(s.z*0.7)*57.3,Math.atan2(s.y,s.x)*57.3]})()"
la,lo=await ef(D); print(la,lo)
r=3.14159265/180
await ef(f"(()=>{{const a={la}*{r},o={lo+25}*{r},c=Math.cos(a);__ef.WORLDS[0].ground.iceAt(new __ef.V3(c*Math.cos(o),c*Math.sin(o),Math.sin(a)),0.05,1);return 1}})()"); await look(la,lo+25,0.4,'cryo'); await look(la,lo+25,8,'cryo8')
await ef("(__ef.Terra.make(__ef.WORLDS[0],'freeze'),1)"); await steps(150,1/10); print(await ef("JSON.stringify(__ef.WORLDS[0].terra)"))
await look(la,lo+20,0.3,'sea'); await look(-12,lo+48,0.3,'land')
