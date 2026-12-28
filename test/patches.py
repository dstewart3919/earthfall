# how many of the ground's patches that are drawn put anything on the screen: each is painted its own colour and counted
await ef("__ef.warm.then(()=>1)"); await steps(3)
J="""(()=>{const E=__ef,T=E.THREE,G=E.here().ground.group,r=E.renderer;E.render();const L=[];G.traverse(o=>{if(o.isMesh&&o.visible&&o.geometry.attributes.aCut)L.push(o)});
const fr=new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(E.camera.projectionMatrix,E.camera.matrixWorldInverse));const D=L.filter(o=>fr.intersectsObject(o));
const w=390,h=844,rt=new T.WebGLRenderTarget(w,h),sc=new T.Scene();sc.matrixWorldAutoUpdate=false;const keep=D.map(o=>o.material);
const m=i=>new T.ShaderMaterial({vertexShader:'#include <common>\\n#include <logdepthbuf_pars_vertex>\\nvoid main(){vec4 q=modelViewMatrix*vec4(position,1.0);gl_Position=projectionMatrix*q;\\n#include <logdepthbuf_vertex>\\n}',fragmentShader:'#include <common>\\n#include <logdepthbuf_pars_fragment>\\nvoid main(){\\n#include <logdepthbuf_fragment>\\ngl_FragColor=vec4('+((i%250)/255).toFixed(6)+','+(Math.floor(i/250)/255).toFixed(6)+',1.0,1.0);}'});
const ob=D.map((o,i)=>{const c=new T.Mesh(o.geometry,m(i));c.matrixAutoUpdate=false;c.matrixWorldAutoUpdate=false;c.matrixWorld.copy(o.matrixWorld);c.frustumCulled=false;sc.add(c);return c});
r.setRenderTarget(rt);r.setClearColor(0,1);r.clear();r.render(sc,E.camera);const px=new Uint8Array(w*h*4);r.readRenderTargetPixels(rt,0,0,w,h,px);r.setRenderTarget(null);
const n=new Map();for(let i=0;i<px.length;i+=4)if(px[i+2]>200){const k=Math.round(px[i])+250*Math.round(px[i+1]);n.set(k,(n.get(k)||0)+1)}
const dist=D.map(o=>o.position.length()),un=dist.filter((d,i)=>!n.has(i));un.sort((a,b)=>a-b);const H=[1,3,10,30,100,300,1000,1e9].map((x,i,a)=>[x,dist.filter(d=>d<x&&d>=(a[i-1]||0)).length,un.filter(d=>d<x&&d>=(a[i-1]||0)).length]);
ob.forEach(o=>o.material.dispose());rt.dispose();return JSON.stringify({visible:L.length,drawn:D.length,seen:n.size,few:[...n.values()].filter(x=>x<9).length,tris:D[0].geometry.index.count/3,H})})()"""
for v,(a,b,h) in {'0.25 km':(40.7,-90,0.25),'2 km':(46.8,-121.8,2),'12 km':(46,8,12),'90 km':(46,8,90),'900 km':(30,10,900)}.items():
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(3); await ef("__ef.settle()"); await steps(1); print(v, await ef(J))
