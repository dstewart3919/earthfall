# low and fast over the sea. OUT=prefix, KMS=speed km/s, ALT=km, LAT/LON, PITCH: nose up while filming, N: pictures
import os
O=os.environ.get('OUT',''); V=os.environ.get('KMS','0.16'); A=os.environ.get('ALT','0.02'); LA=os.environ.get('LAT','27'); LO=os.environ.get('LON','-79'); H=os.environ.get('HOUR','32')
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-("+LO+")-"+H+")%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("""(()=>{__ef.place(LAT,LON,ALT,__ef.WORLDS[0]);const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().cross(e);window.__f=e.multiplyScalar(Math.cos(1.2)).addScaledVector(n,Math.sin(1.2));__ef.face(S.pos.clone().addScaledVector(__f,900));S.snapCamera();return 1})()""".replace('LAT',LA).replace('LON',LO).replace('ALT',A)); await steps(60,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(20,1/30); await ef("(__ef.settle(),1)")
await ef("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas){visibility:hidden!important}';document.head.append(s);return 1})()")
if os.environ.get('RIVER'): print('river',await ef("(()=>{const S=__ef.Ship,W=__ef.WORLDS[0],r=W.ground.land.rivers,V=__ef.V3;const d=r.data;const la="+LA+"/57.29578,lo="+LO+"/57.29578;r.near(Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la),lo,la);const i=r.at.seg,g=W.ground.rivers({C:S.pos.clone().normalize().toArray(),r:8});let b=0,m=1e9;const C=S.pos.clone().normalize().multiplyScalar(6371),P=[];for(let k=0;k<g.pos.length/3;k+=2)P.push(new V((g.pos[k*3]+g.pos[k*3+3])/2,(g.pos[k*3+1]+g.pos[k*3+4])/2,(g.pos[k*3+2]+g.pos[k*3+5])/2).add(C));P.forEach((p,k)=>{const q=p.distanceTo(S.pos);if(q<m&&k<P.length-20){m=q;b=k}});const p=P[b],q=P[b+12];window.__lv=p.length()-6371;S.pos.copy(p);__f=q.clone().sub(p).normalize();return JSON.stringify([+m.toFixed(2),+__lv.toFixed(3),r.at.half])})()")); await steps(30,1/30); await ef('(__ef.settle(),1)'); await steps(10,1/30)
hold="(()=>{const S=__ef.Ship,u=S.pos.clone().normalize();S.landed=false;S.speed="+V+";S.throttle=Math.min(1,"+V+"/0.16);S.boost="+V+">0.17;__f.addScaledVector(u,-__f.dot(u)).normalize();if(!window.__free){S.pos.setLength(6371+"+A+"+(window.__lv||0));__ef.face(S.pos.clone().addScaledVector(__f,900));}return 1})()"
for i in range(int(os.environ.get('N','4'))):
    for k in range(20 if i else 60):
        await ef(hold); await steps(1,1/30)
    await ef("(document.body.classList.add('noui'),1)")
    for j,(x,y) in enumerate(((0,0),(0.8,-0.1))):
        await ef(f"(__ef.Ship.lookX={x},__ef.Ship.lookY={y},__ef.Ship.lookT=0,1)"); await ef(hold); await steps(1,1/60); await shot(f'jet{O}{i}'+'ab'[j])
    await ef("(__ef.Ship.lookX=0,__ef.Ship.lookY=0,1)")
    print(i,await ef("(()=>{const S=__ef.Ship,W=__ef.WORLDS[0],J=W.Surf.wake.U;return JSON.stringify({alt:+(S.alt*1000).toFixed(1),v:+(S.speed*1000).toFixed(0),near:+W.Surf.near.toFixed(2),calm:W.ground.calmSea(),str:+J.uJwB.value.x.toFixed(2),mach:+J.uJwB.value.y.toFixed(2),wk:J.uWk.value.toArray().map(v=>+v.toFixed(2)),live:W.Surf.fx.Spume.live,vis:W.Surf.fx.Spume.mesh.visible})})()"))
# VARS: a file with a list of [name, from, to] put into the spray's shader one after the other, on the same frame
if os.environ.get('VARS'):
    import json
    await ef("(window.__fs=__ef.WORLDS[0].Surf.fx.Spume.mesh.material.fragmentShader,1)")
    for n,a,b in json.load(open(os.environ['VARS'])):
        await ef("(()=>{const m=__ef.WORLDS[0].Surf.fx.Spume.mesh.material,a="+json.dumps(a)+";if(!__fs.includes(a))console.log('NOT THERE');m.fragmentShader=__fs.replace(a,"+json.dumps(b)+");m.needsUpdate=true;return 1})()"); await steps(1,1/500); await steps(1,1/500); await shot(f'jet{O}v{n}')
