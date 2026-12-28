# two builds of one screen pass against each other in the same page, taking turns, so the machine's mood cancels out.  B: lines of  name | code giving [materialA, materialB, target]
import os
await steps(3); await ef("__ef.warm.then(()=>1)")
H=float(os.environ.get('H','900')); await ef(f"(__ef.place(30,10,{H}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3); await ef("__ef.settle()"); await steps(2); await ef("__ef.render()")
AB="""(async(mk,n)=>{const P=__ef.Post,T=__ef.THREE,r=__ef.renderer,g=r.getContext(),px=new Uint8Array(4),f=new Float32Array(4);const [a,b,t]=mk(P,T);
const S=new T.Scene(),q=new T.Mesh(new T.PlaneGeometry(2,2),a),c=new T.OrthographicCamera(-1,1,1,-1,0,1);q.frustumCulled=false;S.add(q);const sync=()=>{r.setRenderTarget(t);t.texture.type===T.UnsignedByteType?g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,px):g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,f)};
const go=m=>{q.material=m;r.setRenderTarget(t);sync();const s=performance.now();r.render(S,c);sync();return performance.now()-s};go(a);go(b);const A=[],B=[];for(let i=0;i<n;i++){A.push(go(a));B.push(go(b))}
const med=x=>x.sort((p,q)=>p-q)[x.length>>2];return [+med(A).toFixed(2),+med(B).toFixed(2)]})"""
for l in os.environ['B'].split(';;'):
    n,c=l.split('|',1); print(n.strip(), await ef(f"{AB}({c},25)"))
