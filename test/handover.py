# the heights where one way of drawing hands over to the next: the same view just below and just above each (1%), and control pairs beside them
import os,json
O=os.environ.get('OUT','ho'); la,lo=[float(x) for x in os.environ.get('AT','46.6,6.6').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-{os.environ.get('HA','35')})%360)+360)%360)/360;return 1}})()"); await steps(2)
async def at(h,n=30):
    await ef(f"""(()=>{{const W=__ef.WORLDS[0];__ef.place({la},{lo},{h});const S=__ef.Ship,V=__ef.THREE.Vector3;S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();const d=Math.min(1.3,0.15+0.25*{h}**0.25);__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-1000*d));S.snapCamera();return 1}})()"""); await steps(2); await ef("__ef.settle()"); await pg.wait_for_timeout(250)
    for k in range(n): await ef("(__ef.front.children.forEach(c=>c.visible=!c.isMesh&&!c.isPoints&&!c.isGroup&&!c.isInstancedMesh),__ef.render(),1)")
grab="""(()=>{const c=document.createElement('canvas');c.width=195;c.height=422;const g=c.getContext('2d');g.drawImage(__ef.renderer.domElement,0,0,195,422);const d=g.getImageData(0,0,195,422).data;const o=window.G0;window.G0=d;if(!o)return 0;let m=0,mx=0;for(let i=0;i<d.length;i+=4){const e=(Math.abs(d[i]-o[i])+Math.abs(d[i+1]-o[i+1])+Math.abs(d[i+2]-o[i+2]))/3;m+=e;if(e>25)mx++}return [+(m/(d.length/4)).toFixed(2),+(100*mx/(d.length/4)).toFixed(2)]})()"""
for h in [float(x) for x in os.environ.get('H','8,16,30,70,120,155,175,300,600,860,900,950,1500,2600,3000,3400').split(',')]:
    await at(h*0.995); await ef("(__ef.render(),"+grab+",1)"); 
    if os.environ.get('SAVE'): await shot(f'{O}_{h:g}a')
    await at(h*1.005); r=await ef("(__ef.render(),"+grab+")"); 
    if os.environ.get('SAVE'): await shot(f'{O}_{h:g}b')
    print(h,r,flush=True)
