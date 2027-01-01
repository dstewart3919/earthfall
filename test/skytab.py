# the sky from a table against the sky added up per pixel: the same frame both ways, how far apart, and what the air's pass costs
import os,json
O=os.environ.get('OUT','st')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("""(window.haze=k=>{const v=__ef.Post.uA.uSky.value; if(k) delete v.w,v.w=1; else Object.defineProperty(v,'w',{get:()=>0,set(){},configurable:true})},
window.grab=()=>{__ef.render();const c=__ef.renderer.domElement,o=document.createElement('canvas');o.width=c.width;o.height=c.height;const x=o.getContext('2d');x.drawImage(c,0,0);return x.getImageData(0,0,c.width,c.height).data},
window.pair=()=>{const one=()=>{haze(1);const a=grab();haze(0);const b=grab();haze(1);let d=0,m=0,n=0;for(let i=0;i<a.length;i++){if(i%4==3)continue;const e=Math.abs(a[i]-b[i]);d+=e;if(e>m)m=e;if(e>4)n++}return [+(d/a.length*4/3).toFixed(3),m,+(n/a.length*400/3).toFixed(2)]};return one()},1)""")
T="""(()=>{const P=__ef.Post,r=__ef.renderer,g=r.getContext(),f=new Float32Array(4);const L=P.lit;const m=P.air();const sc=new __ef.THREE.Scene(),q=new __ef.THREE.Mesh(new __ef.THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;sc.add(q);const cam=new __ef.THREE.Camera();
const go=()=>{r.setRenderTarget(L);const t=performance.now();r.render(sc,cam);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,f);return performance.now()-t};const A=[],B=[];for(let i=0;i<5;i++){haze(1);A.push(go());haze(0);B.push(go())}haze(1);const md=x=>+x.sort((a,b)=>a-b)[2].toFixed(1);return [md(A),md(B)]})()"""
async def look(name,what=''):
    if what: await ef(what)
    await steps(8); await ef("__ef.settle()"); a=await ef("pair()"); t=await ef(T); print(name,'diff mean/max/%>4',a,'ms table/steps',t,flush=True)
    if os.environ.get('PIC'):
        await ef("(haze(1),__ef.render(),1)"); await shot(f'{O}_{name}_t'); await ef("(haze(0),__ef.render(),1)"); await shot(f'{O}_{name}_s'); await ef("(haze(1),1)")
P=lambda la,lo,h,w='':f"(__ef.place({la},{lo},{h}{w}),__ef.Ship.landed=false,__ef.Ship.speed=0,__ef.Ship.throttle=0,1)"
only=os.environ.get('ONLY','').split(',')
D=".at.C"
def T2(la,lo,h,f): return P(la,lo,h).replace(',1)',f",(()=>{{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize(),t=new __ef.THREE.Vector3(1,0.3,0).cross(u).normalize();__ef.face(S.pos.clone().addScaledVector(t,100).addScaledVector(u,-100*{f}))}})(),1)")
V=[('low',P(40.6,-74.2,0.6)),('hills',T2(46.5,8.2,4.5,0.1)),('ten',P(36.1,-112.1,10)),('forty',T2(36.1,-112.1,40,0.15)),('h100',T2(36.1,-112.1,100,0.3)),('h400',T2(30,-100,400,0.6)),('h1500',T2(20,-90,1500,1.2)),('h2900',T2(20,-90,2900,2)),('dusk1',T2(20,-5,2,0)),('dusk100',T2(20,-5,120,0.2)),('dusk900',T2(20,0,900,0.8)),('night',P(12,88,1))]
for n,w in V:
    if only==[''] or n in only: await look(n,w)
