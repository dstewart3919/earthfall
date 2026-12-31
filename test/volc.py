# volcanoes. V=name:km away:km up over the top:bearing (degrees, from it to you):SUN hour angle (180 night) ; ...   T=s to run on. Pictures vo_*
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
for i,q in enumerate(os.environ.get('V','Etna:9:1.5:200:40;Etna:2.2:.9:200:40;Kilauea:4:1.6:90:180;Mayon:12:2:160:40').split(';')):
    n,d,h,az,sun=q.split(':')
    at=json.loads(await ef(f"(()=>{{const v=__ef.WORLDS[0].Volcano.all.find(q=>q.v.name==='{n}').v;return JSON.stringify([v.la,v.lo,v.top,v.does])}})()")); la,lo,top,_=at
    await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-({sun}))%360)+360)%360)/360;return 1}})()"); await steps(2)
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.V3,v=W.Volcano.all.find(q=>q.v.name==='{n}').v,u=new V(...v.up),e=new V(...v.e),n=new V(...v.n),b={az}/57.2958,p=u.clone().addScaledVector(e,Math.sin(b)*{d}/6371).addScaledVector(n,Math.cos(b)*{d}/6371).normalize();
      __ef.place(Math.asin(p.z)*57.29578,Math.atan2(p.y,p.x)*57.29578,1,W);const S=__ef.Ship;S.pos.copy(p).multiplyScalar(6371+{top}+{h});S.landed=false;S.speed=0;S.throttle=0;__ef.face(u.clone().multiplyScalar(6371+{top}+{os.environ.get('UP','.1')}));S.landed=false;S.speed=0;S.snapCamera();return 1}})()""")
    await steps(40,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(30,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1200))"); await steps(int(float(os.environ.get('T','1'))*30),1/30); await shot(f"vo_{os.environ.get('OUT','')}{i}")
    print(n,await ef("(()=>{const W=__ef.WORLDS[0].Volcano;return JSON.stringify([...W.live.values()].map(o=>[o.v.name,+o.k.toFixed(2),o.mesh.geometry.index.count/3,o.mesh.visible]))+' '+W.plumes.pool.puff.filter(m=>m.visible).length+' alt '+__ef.Ship.alt.toFixed(2)})()"))
if os.environ.get('NOSMOKE'):
    await ef("(()=>{const P=__ef.WORLDS[0].Volcano.plumes;for(const m of [...P.pool.puff,...P.pool.drop])m.layers.set(9);return 1})()"); await shot('vo_x')
