# flies from the ground to orbit (WAY=up) or from orbit to the ground (WAY=down) and looks for jumps in the picture:
# a picture that changes steadily cancels out in I(t)-2I(t-1)+I(t-2); what is left over is a pop. Saves the two pictures round the worst
import os,json,base64
O=os.environ.get('OUT','pop'); way=os.environ.get('WAY','up'); N=int(os.environ.get('N','1500')); dt=float(os.environ.get('DT','0.0333'))
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
la,lo=os.environ.get('AT','46.6,6.6').split(',')
await ef(f"""(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-35)%360)+360)%360)/360;const S=__ef.Ship,V=__ef.THREE.Vector3;
if('{way}'==='up'){{__ef.place({la},{lo},1.2);S.landed=false;S.speed=0.5}}else{{__ef.place({la},{lo},{os.environ.get('FROM','2500')});S.landed=false;S.speed=0}}
const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,'{way}'==='up'?-250:-700));S.snapCamera();return 1}})()"""); await steps(4); await ef("__ef.settle()")
for k in range(40): await ef("(__ef.render(),1)")
await ef(f"""(()=>{{const cv=__ef.renderer.domElement,w=98,h=211,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{{willReadFrequently:true}});
const big=()=>{{const b=document.createElement('canvas');b.width=390;b.height=844;b.getContext('2d').drawImage(cv,0,0,390,844);return b}};
let A=null,B=null,bp=null;const top=[],all=[];
window.POP={{one(){{const S=__ef.Ship,W=__ef.WORLDS[0];
 const u=S.pos.clone().sub(W.C),alt=u.length()-6371;
 // a steady climb by hand: same pace on a log scale, same way of looking
 const k='{way}'==='up'?{os.environ.get('K','0.0062')}:-{os.environ.get('K','0.0062')},a2=Math.max(0.25,(alt+0.15)*Math.exp(k)-0.15),p=u.normalize(),E=W.outw(new __ef.THREE.Vector3(0,0,1)).cross(p).normalize();
 S.pos.copy(W.C).addScaledVector(p,6371+a2).addScaledVector(E,Math.min(0.03,a2*0.004));S.speed=0;S.throttle=0;
 const d=0.25+0.45*Math.min(1,Math.max(0,Math.log(a2/5)/Math.log(300)));__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-1000*d));S.snapCamera();
 __ef.step(1,{dt});if({1 if os.environ.get('BARE') else 0})__ef.front.children.forEach(c=>c.visible=!!c.isLight);__ef.render();g.drawImage(cv,0,0,w,h);const I=g.getImageData(0,0,w,h).data,F=new Float32Array(w*h);for(let i=0;i<F.length;i++)F[i]=I[i*4]*.3+I[i*4+1]*.6+I[i*4+2]*.1;
 const now=big();let m=0,mt=0;if(A&&B){{const T=new Float32Array(10*22);for(let y=0;y<h;y++)for(let x=0;x<w;x++){{const i=y*w+x,e=Math.abs(F[i]-2*B[i]+A[i]);m+=e;T[Math.min(21,(y/9.7)|0)*10+Math.min(9,(x/9.8)|0)]+=e}}m/=F.length;let ix=0;T.forEach((v,i)=>{{if(v>mt){{mt=v;ix=i}}}});mt/=95;all.push([+a2.toFixed(3),+m.toFixed(2),+mt.toFixed(1),ix%10,(ix/10)|0]);
  top.push([mt+m*3,a2,bp,now]);top.sort((p,q)=>q[0]-p[0]);if(top.length>14)top.pop()}}
 A=B;B=F;bp=now;return a2}},
 end(){{return JSON.stringify({{all,top:top.map(t=>[t[0],t[1],t[2].toDataURL('image/jpeg',.85),t[3].toDataURL('image/jpeg',.85)])}})}}}};return 1}})()""")
a=0
for k in range(N):
    a=await ef("POP.one()")
    if k%200==0: print(k,round(a,2),flush=True)
    if (way=='up' and a>6000) or (way!='up' and a<=0.26): break
r=json.loads(await ef("POP.end()")); json.dump(r['all'],open(f'/tmp/{O}.json','w'))
for i,t in enumerate(r['top']):
    for j in (0,1): open(f'shots/{O}_{i}_{j}.jpg','wb').write(base64.b64decode(t[2+j].split(',')[1]))
    print(i,round(t[0],1),'km',round(t[1],2))
