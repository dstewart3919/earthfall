# what each thing in the scene costs: at some stops of the tour every material is hidden in turn (V: which stops)
import os, json
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("""(()=>{window.__row=()=>{let q=7;Math.random=()=>{q=(q*1664525+1013904223)%4294967296;return q/4294967296}};
// low over a world's day side (or its night side), looking along the ground or a little down
window.__at=(i,h,side,dip,la)=>{const W=__ef.WORLDS[i];let L=0,b=-9;for(let l=-180;l<180;l+=4){__ef.place(la,l,h,W);const u=__ef.Ship.pos.clone().sub(W.C).normalize(),s=(W.first?W.sun.clone():W.outw(W.sun.clone(),new __ef.V3()));const d=-Math.abs(u.dot(s)-side);if(d>b){b=d;L=l}}
 if(i===0&&h<30&&side>0){const G=[[40.7,-74],[47,8],[23,10],[39,-106],[-15,-55],[-25,135],[48,105],[33,-114],[5,20],[28,86]];b=-9;for(const [a,o] of G){__ef.place(a,o,h,W);const d=-Math.abs(__ef.Ship.pos.clone().sub(W.C).normalize().dot(W.sun)-side);if(d>b){b=d;la=a;L=o}}}
 __ef.place(la,L,h,W);const S=__ef.Ship,u=S.pos.clone().sub(W.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,dip).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0.4;S.snapCamera();return L}})()""")
R="""(()=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,px=new Float32Array(4);__ef.render();const T=(s,n=5)=>{const D=[];for(let i=0;i<n;i++){r.setRenderTarget(P.scene);r.clear();g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);const a=performance.now();r.render(s,__ef.camera);g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);D.push(performance.now()-a)}D.sort((a,b)=>a-b);return D[n>>1]};
const out={};for(const [n,s] of [['worlds',__ef.world],['ship',__ef.front]]){const M=new Map();s.traverseVisible(m=>{if((m.isMesh||m.isPoints||m.isLine)&&m.material){const k=m.material;M.has(k)||M.set(k,[]);M.get(k).push(m)}});const all=T(s,9),L=[];for(const [k,ms] of M){const tri=ms.reduce((a,m)=>a+(m.geometry.index?m.geometry.index.count:(m.geometry.attributes.position||{count:0}).count)/3*(m.geometry.instanceCount<1e6?m.geometry.instanceCount:m.count||1),0);ms.forEach(m=>m.visible=false);const d=all-T(s);ms.forEach(m=>m.visible=true);if(d>1.2)L.push([+d.toFixed(1),ms.length+'x',Math.round(tri)+' tri',ms[0].name||'',k.type,'ro'+ms[0].renderOrder,Object.keys(k.uniforms||{}).slice(0,9).join()])}L.sort((a,b)=>b[0]-a[0]);out[n]=[+all.toFixed(1),L]}return JSON.stringify(out)})()"""
seen={0}
for v in os.environ.get('V','0:0.25,0:2,0:90,0:900,1:0.25,2:0.25,5:2,5:900,10:3000').split(','):
    i,h=v.split(':'); i=int(i)
    if i not in seen: await ef(f"__ef.raise({i})"); seen.add(i)
    await ef(f"(__ef.landfall(__ef.WORLDS[{i}],null),1)"); await steps(3,1/60); await ef(f"__at({i},{h},0.6,-0.2,12)"); await steps(1,1e-4); await ef("__ef.settle()"); await steps(8,1/30)
    o=json.loads(await ef(R)); print('==',await ef(f"__ef.WORLDS[{i}].name"),h,'km')
    for n in o:
        print(' ',n,o[n][0],'ms')
        for l in o[n][1][:8]: print('    ',*l)
