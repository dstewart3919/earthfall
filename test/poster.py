await ef("window.__near=.62");WIDE=(await ef('innerWidth/innerHeight'))>1.2
import asyncio
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
W="__ef.WORLDS[0]"; hx={}
# dist: from the planet in radii. (h,v): where the planet stands in the picture, radians right and up of the middle. (lx,ly): from where round the ship we look. b: bank
async def pose(dist,h,v,lx,ly,b=.3,side=.55):
    await ef("(()=>{const V=__ef.V3,S=__ef.Ship,w=%s,s=w.sun.clone(),z=new V(0,0,1),e=z.clone().cross(s).normalize();const p=s.clone().multiplyScalar(%f).addScaledVector(e,.8).addScaledVector(z,.18).normalize();S.pos.copy(w.C).addScaledVector(p,6371*%f);S.landed=false;S.speed=0;S.throttle=0;S.auto=null;S.toss=null;S.scuff=0;S.soot=0;S.glow=0;const t=p.clone().negate();S.q.setFromRotationMatrix(new __ef.THREE.Matrix4().lookAt(new V(),t,z));S.axes()})()"%(W,side,dist))
    for k in range(3):
        await ef("(()=>{const V=__ef.V3,S=__ef.Ship,T=__ef.THREE;S.lookX=%f;S.lookY=%f;S.lookT=0;S.bank=0;S.snapCamera();S.followCamera(0,S.pos.clone().normalize());const c=S.camQ,to=%s.C.clone().sub(S.camPos).normalize(),r=new V(1,0,0).applyQuaternion(c),u=new V(0,1,0).applyQuaternion(c),f=new V(0,0,-1).applyQuaternion(c);const want=f.clone().addScaledVector(r,Math.tan(%f)).addScaledVector(u,Math.tan(%f)).normalize();S.q.premultiply(new T.Quaternion().setFromUnitVectors(want,to));S.axes();})()"%(lx,ly,W,h,v))
    await ef("__ef.Shed.Shed.rime=0;__ef.Shed.Shed.ice=0;__ef.Shed.Shed.blast=0;__ef.Ship.lookX=%f;__ef.Ship.lookY=%f;__ef.Ship.lookT=0;__ef.Ship.push=1"%(lx,ly)); await steps(1,1/240)
    await ef("__ef.Ship.lookX=%f;__ef.Ship.lookY=%f;__ef.Ship.lookT=0;__ef.Ship.bank=%f;__ef.Feel.hull.visible=false;__ef.Feel.loose.visible=false;__ef.Ship.burn=1.5"%(lx,ly,b)); await steps(1,1/240)
async def snap(n):
    await ef("__ef.render()"); d=await ef("(()=>{__ef.render();return document.getElementById('c').toDataURL('image/png')})()"); import base64; open(f'/home/claude/ef/shots/{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
C=[(2.5,.36,.04,.42,-.30,.30),(2.5,.36,.04,.15,-.36,.25)] if WIDE else [(2.75,.0,.07,.42,-.30,.30),(2.75,.0,.07,-.45,-.28,-.30),(2.9,.0,.09,.0,-.38,.0)]
await pose(*C[0]); await ef(f"{W}.state.integ=.0004;{W}.end.impactAt({W}.toLocal(__ef.Ship.pos,new __ef.V3()).normalize(),260,1)")
await ef("(()=>{const F=__ef.Post.uF;for(const k of ['uHwN','uHaze'])Object.defineProperty(F[k],'value',{get(){return 0},set(){},configurable:true})})()")
for k in range(600):
    await steps(2,1/30); await asyncio.sleep(.015)
    if await ef(f"{W}.state.crack")>=1: break
await steps(70,1/30); n=0
for a in C: await pose(*a); await snap(('w' if WIDE else 'q')+str(n)); n+=1
