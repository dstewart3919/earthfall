# big hits on the sea and on a coast, seen from orbit and from low down. OUT=prefix
import os
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); O=os.environ.get('OUT','')
D="((la,lo)=>new __ef.V3(Math.cos(la/57.29578)*Math.cos(lo/57.29578),Math.cos(la/57.29578)*Math.sin(lo/57.29578),Math.sin(la/57.29578)))"
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-(-80)-32)%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("__ef.setMode('strike')"); await ef("__ef.view('near',28,-79)"); await steps(3)
await ef(f"__ef.fire('meteor',{D}(28.2,-80.4))"); await ef(f"__ef.fire('asteroid',{D}(27.5,-73))"); await steps(200); await ef('__ef.settle()'); await steps(1); await shot('se_'+O+'0')
await steps(500); await ef('__ef.settle()'); await steps(1); await shot('se_'+O+'1')
await ef("__ef.setMode('flight')"); await steps(3)
async def look(n,la,lo,A,hd,dip):
    await ef(f"""(()=>{{__ef.place({la},{lo},{A},__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),no=u.clone().cross(e),h={hd}*Math.PI/180,f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(60,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await steps(3,1/30); await shot('se_'+O+n)
    print(n,await ef("(()=>{const S=__ef.WORLDS[0].Surf;return JSON.stringify([S&&S.near,__ef.WORLDS[0].ground.calmSea&&__ef.WORLDS[0].ground.calmSea(),__ef.Ship.alt])})()"))
await look('2',27.2,-79.2,3,0,.25)
await look('3',26.2,-77.0,6,75,.25)
await look('4',28.0,-79.6,1.2,300,.12)

print(await ef("""(()=>{const W=__ef.WORLDS[0],g=W.ground,p=__ef.Ship.pos.clone().normalize(),V=__ef.V3,e=new V(0,0,1).cross(p).normalize(),n=p.clone().cross(e),out=[];
for(let j=6;j>=-6;j--){let r='';for(let i=-6;i<=6;i++){const d=p.clone().addScaledVector(e,i*3/6371).addScaledVector(n,j*3/6371).normalize(),o={};const h=g.heightAt(d.x,d.y,d.z,.008);g.sampleGround(d.x,d.y,d.z,.008,o);r+=(h.toFixed(2)+(o.wet?'w':'d')).padStart(9)}out.push(r)}
const o={};g.sampleGround(p.x,p.y,p.z,.008,o);
const near=[];g.group.traverse(m=>{if(m.isMesh&&m.visible&&m.geometry.attributes.aH&&m.position.length()<60&&m.parent===g.group){const H=m.geometry.attributes.aH.array,C=m.geometry.attributes.aCut.array;let a=1e9,b=-1e9,c=0;for(let q=0;q<33*33;q++){a=Math.min(a,H[q]);b=Math.max(b,H[q]);c=Math.max(c,C[q])}near.push([+m.position.length().toFixed(1),+a.toFixed(2),+b.toFixed(2),+c.toFixed(2),m.layers.mask])}});
const M=g.group.children.filter(m=>m.isMesh&&m.visible&&m.geometry.attributes.aH&&m.position.length()<40);let F=[];for(const m of M){const P=m.geometry.attributes.position.array;let lo=1e9,hi=-1e9;for(let q=0;q<33*33;q+=8){const w=p.clone().multiplyScalar(0);const x=P[q*3]+m.position.x+W.eye.x,y=P[q*3+1]+m.position.y+W.eye.y,z=P[q*3+2]+m.position.z+W.eye.z,r=Math.hypot(x,y,z),want=g.heightAt(x/r,y/r,z/r,.008);const df=(r-6371)-want;lo=Math.min(lo,df);hi=Math.max(hi,df)}F.push([+m.position.length().toFixed(1),+lo.toFixed(2),+hi.toFixed(2)])}out.push('mesh minus height '+JSON.stringify(F.filter(f=>Math.abs(f[1])+Math.abs(f[2])>.3).slice(0,30)));return out.join('\\n')+'\\n'+JSON.stringify(o)+'\\n'+JSON.stringify(near.sort((a,b)=>a[0]-b[0]).slice(0,24))})()"""))
