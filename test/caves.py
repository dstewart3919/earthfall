# walls that hang over: a hole on land seen from inside, the sheets of ground at a place, and flying in under the roof
import os,json
O=os.environ.get('OUT','cv')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1000); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("""(()=>{const W=__ef.WORLDS[%s];window.W=W;const s=W.sun,la=%s;let best=[0,99];for(let lo=-180;lo<180;lo++){const c=Math.cos(la/57.3),q=Math.asin(c*Math.cos(lo/57.3)*s.x+c*Math.sin(lo/57.3)*s.y+Math.sin(la/57.3)*s.z)*57.3;if(Math.abs(q-40)<best[1])best=[lo,Math.abs(q-40)]}window.LO=best[0];return best})()"""%(os.environ.get('W','0'),os.environ.get('LA','40')))
if os.environ.get('W','0')!='0': await ef("(async()=>{await W.raise();__ef.landfall(W,null);return 1})()"); await steps(10)
print(await ef("""(()=>{const la=%s/57.3,lo=LO/57.3,V=__ef.THREE.Vector3,d=new V(Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la));window.D0=d;const c=W.Deform.add(d,%s,%s,W.state.t-4000);window.C=c;W.ground.invalidate(d,c.a*4);__ef.place(%s,LO,3,W);
// where does a wall hang over most
let best=null;const e1=new V(-d.y,d.x,0).normalize(),e2=d.clone().cross(e1);for(let a=0;a<6.28;a+=0.1)for(let t=0.2;t<1.05;t+=0.01){const p=d.clone().addScaledVector(e1,Math.cos(a)*t*c.a).addScaledVector(e2,Math.sin(a)*t*c.a).normalize(),n=W.ground.sheets(p);if(n===3){const q=W.ground.sheet;const g=q[1]-q[0];if(!best||g*Math.min(1,(q[2]-q[1])*2)>best.g)best={g:g*Math.min(1,(q[2]-q[1])*2),p,a,t,s:[...q]}}}
window.B=best;return best?[best.a,best.t,best.s,best.g]:'no roof anywhere'})()"""%(os.environ.get('LA','40'),os.environ.get('RAD','60'),os.environ.get('DEP','22'),os.environ.get('LA','40'))))
look="""(()=>{const V=__ef.THREE.Vector3,S=__ef.Ship,d=D0,out=B.p.clone().sub(d).normalize(),c=C,at=d.clone().addScaledVector(out,c.a*Math.max(0.0,B.t-%s)).normalize(),h=B.s[0]+(B.s[1]-B.s[0])*%s;S.pos.copy(W.outw(at)).multiplyScalar((6371+h)*W.s).add(W.C);S.at=W;S.landed=false;S.speed=S.throttle=0;const tp=W.outw(B.p.clone()).multiplyScalar((6371+B.s[0]+(B.s[1]-B.s[0])*0.6)*W.s).add(W.C);__ef.face(tp);S.snapCamera();return [S.alt,at.distanceTo(B.p)*6371]})()"""
for i,(dt,f) in enumerate(((0.12,1.6),(0.06,0.5),(0.02,0.35))):
    print(await ef(look%(dt,f))); await steps(2); await ef("__ef.settle()")
    for k in range(40): await ef("(__ef.render(),1)")
    await shot(f'{O}_{i}')
await ef('''(()=>{const V=__ef.THREE.Vector3,S=__ef.Ship,d=D0,out=B.p.clone().sub(d).normalize(),at=d.clone().addScaledVector(out,C.a*(B.t-0.05)).normalize();S.pos.copy(W.outw(at)).multiplyScalar((6371+B.s[0]+0.35*(B.s[1]-B.s[0]))*W.s).add(W.C);S.had.copy(S.pos);const tp=W.outw(B.p.clone()).multiplyScalar((6371+B.s[0]+(B.s[1]-B.s[0])*0.3)*W.s).add(W.C);S.speed=0;S.landed=false;__ef.face(tp);S.snapCamera();S.throttle=1;return 1})()''')
L=[]
for k in range(700):
    await ef("(__ef.step(2,1/60),1)")
    if k%50==0: L.append(await ef("[+__ef.Ship.alt.toFixed(3),+__ef.Ship.speed.toFixed(3),__ef.Ship.cave?1:0,+Math.min(99,W.ground.room).toFixed(2)]"))
print(L); await ef("__ef.settle()"); await shot(f'{O}_3')
