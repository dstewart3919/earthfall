# how far off would a patch's outline be, in pixels of the world's picture, with every 2nd, 4th, 8th of its points? shares of visible patches
import os,json
la,lo=[float(x) for x in os.environ.get('AT','46.6,6.6').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)")
for h in [float(x) for x in os.environ.get('ALTS','0.3,3,12,40,160,1200').split(',')]:
    dip=min(1.2,0.15+0.25*(h**0.25))
    await ef(f"""(()=>{{const W=__ef.WORLDS[0];__ef.place({la},{lo},{h});__ef.Ship.landed=false;const S=__ef.Ship,V=__ef.THREE.Vector3;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-1000*{dip}));S.snapCamera();return 1}})()"""); await steps(4); await ef("__ef.settle()"); await ef("(__ef.render(),1)")
    r=await ef("""(()=>{const W=__ef.WORLDS[0],cam=__ef.camera,T=__ef.THREE,pm=new T.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse),fr=new T.Frustum().setFromProjectionMatrix(pm),pix=2*Math.tan(cam.fov*Math.PI/360)/__ef.Post.h;
const ms=[];W.ground.Kept&&0;const G=[];__ef.world.traverse(o=>{if(o.isMesh&&o.visible&&o.geometry.attributes.aCut&&o.geometry.attributes.position.count===33*33+132&&o.parent.visible&&!(o.parent.isMesh))G.push(o)});
let n=0,seen=0,c=[0,0,0],cut={},k=G.map(m=>{n++;const s=m.geometry.boundingSphere.clone();s.center.copy(m.position);if(!fr.intersectsSphere(s))return null;seen++;const P=m.geometry.attributes.position.array,N=m.geometry.attributes.normal.array,at=(i,j)=>(j*33+i)*3,d=Math.max(m.position.length()-s.radius*0.8,s.radius*0.2),up=m.position.clone().add(W.ground.eye).normalize();
const e=[2,4,8].map(q=>{let w=0;for(let j=0;j<=32;j++)for(let i=0;i<=32;i++){const a=Math.min(32-q,Math.floor(i/q)*q),b=Math.min(32-q,Math.floor(j/q)*q),u=(i-a)/q,v=(j-b)/q;let x=0;for(let t=0;t<3;t++){const A=P[at(a,b)+t],B=P[at(a+q,b)+t],C=P[at(a,b+q)+t],D=P[at(a+q,b+q)+t],f=u+v<=1?A+(B-A)*u+(C-A)*v:D+(C-D)*(1-u)+(B-D)*(1-v);x+=(P[at(i,j)+t]-f)*up.getComponent(t)}w=Math.max(w,Math.abs(x))}return w/d/pix});return e}).filter(Boolean);
const q=(t,i)=>+(k.filter(e=>e[i]<t).length/k.length*100).toFixed(0);return JSON.stringify({patches:n,inview:seen,step2:[.5,.8,1.2,2].map(t=>q(t,0)),step4:[.5,.8,1.2,2].map(t=>q(t,1)),step8:[.5,.8,1.2,2].map(t=>q(t,2))})})()"""); print(h,r,flush=True)
