# which faces of the ship's hull are seen from behind (inside out in the model): writes shots/backs.json
await ef("__ef.warm.then(()=>1)")
r=await ef("""(()=>{const T=__ef.THREE||null,r=__ef.renderer,g=r.getContext();const MM=[];__ef.front.traverse(o=>{if(o.isMesh&&/^Obsidian_Dagger_[12]$/.test(o.name)&&!MM.some(m=>m.name===o.name))MM.push(o)});MM.sort((a,b)=>a.name<b.name?-1:1);const G=MM[0].geometry,P=G.attributes.position,ix=1,Q=[];for(const m of MM){const g=m.geometry,a=g.attributes.position;for(const k of g.index.array)Q.push(a.getX(k),a.getY(k),a.getZ(k))}const p=new Float32Array(Q),n=p.length/9;
let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<p.length;i++){const a=i%3;lo[a]=Math.min(lo[a],p[i]);hi[a]=Math.max(hi[a],p[i])}const c=lo.map((v,i)=>(v+hi[i])/2),R=Math.hypot(...hi.map((v,i)=>v-c[i]));
const cv=document.createElement('canvas'),S=1400;cv.width=cv.height=S;const q=cv.getContext('webgl2',{antialias:false,preserveDrawingBuffer:true});
const sh=(t,s)=>{const x=q.createShader(t);q.shaderSource(x,s);q.compileShader(x);return x};const pr=q.createProgram();
q.attachShader(pr,sh(q.VERTEX_SHADER,'#version 300 es\\nin vec3 p;uniform vec3 X,Y,Z;flat out int id;void main(){id=gl_VertexID/3;gl_Position=vec4(dot(p,X),dot(p,Y),dot(p,Z)*.9,1.);}'));
q.attachShader(pr,sh(q.FRAGMENT_SHADER,'#version 300 es\\nprecision highp float;flat in int id;out vec4 o;void main(){o=vec4(float(id&255),float((id>>8)&255),float((id>>16)&255),gl_FrontFacing?1.:255.)/255.;}'));
q.linkProgram(pr);q.useProgram(pr);for(let i=0;i<p.length;i++)p[i]=(p[i]-c[i%3])/R*1.9;const b=q.createBuffer();q.bindBuffer(q.ARRAY_BUFFER,b);q.bufferData(q.ARRAY_BUFFER,p,q.STATIC_DRAW);const l=q.getAttribLocation(pr,'p');q.enableVertexAttribArray(l);q.vertexAttribPointer(l,3,q.FLOAT,false,0,0);q.enable(q.DEPTH_TEST);q.viewport(0,0,S,S);
const N=160,cnt=new Uint32Array(n),px=new Uint8Array(S*S*4);let bk=0,fr=0;
for(let k=0;k<N;k++){const y=1-2*(k+.5)/N,s=Math.sqrt(1-y*y),t=k*2.39996,z=[Math.cos(t)*s,y,Math.sin(t)*s],u=Math.abs(y)>.9?[1,0,0]:[0,1,0],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nm=a=>{const h=Math.hypot(...a);return a.map(v=>v/h)},X=nm(cr(u,z)),Y=cr(z,X);
q.uniform3fv(q.getUniformLocation(pr,'X'),X);q.uniform3fv(q.getUniformLocation(pr,'Y'),Y);q.uniform3fv(q.getUniformLocation(pr,'Z'),z.map(v=>-v));q.clearColor(0,0,0,0);q.clear(16640);q.drawArrays(q.TRIANGLES,0,n*3);q.readPixels(0,0,S,S,q.RGBA,q.UNSIGNED_BYTE,px);
for(let i=0;i<px.length;i+=4){if(px[i+3]===255){bk++;cnt[px[i]|px[i+1]<<8|px[i+2]<<16]++}else if(px[i+3])fr++}}
const L=[];for(let i=0;i<n;i++)if(cnt[i])L.push([i,cnt[i]]);L.sort((a,b)=>b[1]-a[1]);return JSON.stringify({n,verts:P.count,indexed:!!ix,attrs:Object.keys(G.attributes),kinds:Object.values(G.attributes).map(a=>[a.constructor.name,a.array.constructor.name,a.normalized,!!a.isInterleavedBufferAttribute]),bk,fr,L})})()""")
import json; d=json.loads(r); open('shots/backs.json','w').write(r)
L=d.pop('L'); print(d,len(L)); t=sum(c for _,c in L); a=0
for k,(i,c) in enumerate(L):
    a+=c
    if k in (10,30,100,200,400,800,1500,3000): print(k,c,round(a/t,3))
