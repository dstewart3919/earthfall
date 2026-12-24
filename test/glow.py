await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
L="(()=>{const f=__ef.WORLDS[0].end.group.children.find(c=>c.geometry&&c.geometry.attributes.aL);const a=f.geometry.attributes.aL.array;return [f.visible,[...a].filter((x,i)=>i%2==0&&x>0.01).length,f.material.uniforms.uK.value]})()"
T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4),a=[];for(let i=0;i<7;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);return Math.round(a[3])})()"
# frame of places: s towards the sun, z north
async def at(pos,look,alt,n,k=6):
    await ef("(()=>{const V=__ef.V3,S=__ef.Ship,w=__ef.WORLDS[0],s=w.sun.clone(),z=new V(0,0,1),e=z.clone().cross(s).normalize(),q=s.clone().addScaledVector(z,-s.z).normalize();const p=(%s).normalize();S.pos.copy(w.C).addScaledVector(p,6371+%s);S.landed=false;S.speed=0;S.throttle=0;S.auto=null;const L=(%s);__ef.face(S.pos.clone().addScaledVector(L,1e5))})()"%(pos,alt,look)); await steps(k,1/30); await ef("__ef.settle()"); await steps(2,1/30); await shot(n); print(n,await ef(T),'ms',await ef(L),flush=True)
await ef("__ef.Shed.Shed.rime=0")
await at("z.clone().multiplyScalar(.80).addScaledVector(q,-.6)","z.clone().multiplyScalar(.55).addScaledVector(q,.5).addScaledVector(p,-.22)",900,'n0')
await ef("__ef.Storm.k=1"); await at("z.clone().multiplyScalar(.80).addScaledVector(q,-.6)","z.clone().multiplyScalar(.55).addScaledVector(q,.5).addScaledVector(p,-.22)",900,'n1',1)
await ef("__ef.Storm.k=1"); await at("z.clone().multiplyScalar(.90).addScaledVector(q,-.42)","e.clone().addScaledVector(p,.12)",190,'n2',1)
await ef("__ef.Storm.k=0"); await at("q.clone().multiplyScalar(-.30).addScaledVector(e,.95).addScaledVector(z,.2)","q.clone().addScaledVector(p,-.34)",420,'n3')
await at("q.clone().multiplyScalar(-1).addScaledVector(e,.25).addScaledVector(z,.45)","z.clone().addScaledVector(p,-1.7)",3600,'n4',30)
await ef("(()=>{const w=__ef.WORLDS[0],V=__ef.V3;w.end.impactAt(w.toLocal(__ef.Ship.pos,new V()).normalize().add(new V(0,.0,.02)).normalize(),160,.02)})()"); await steps(60,1/30); await shot('n5'); await steps(90,1/30); await shot('n6')
await ef("__ef.Storm.next=0"); await ef("(()=>{const S=__ef.Ship;__ef.face(__ef.WORLDS[10].C)})()"); await at("q.clone().addScaledVector(z,.4)","q.clone().multiplyScalar(1)",9000,'n7',5)
for i in range(3): await steps(210,1/30); await shot('n%d'%(8+i)) if i<2 else None
print(await ef("[__ef.Storm.t,__ef.Storm.k,__ef.Wx.now.wind]"))
