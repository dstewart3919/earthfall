# where the ground's shader spends its time: it is cut off after each part in turn, and timed
import json, os
await ef("__ef.warm.then(()=>1)"); await steps(3)
J="""(()=>{const E=__ef.here().ground,ms=new Set();E.group.traverse(o=>{if(o.isMesh&&o.material.fragmentShader)ms.add(o.material)});window.__gm=[...ms].map(m=>[m,m.fragmentShader]);window.__cut=(a,ret)=>{let hits=0;for(const[m,s]of __gm){let t=s;if(a){const i=t.indexOf(a);if(i>=0){hits++;t=t.slice(0,i)+ret+t.slice(i)}}m.fragmentShader=t;m.needsUpdate=true}return hits};
window.__time=async()=>{const r=__ef.renderer,g=r.getContext(),px=new Float32Array(4),D=[],P=__ef.Post;const sync=()=>g.readPixels(0,0,1,1,g.RGBA,g.FLOAT,px);__ef.step(1,0.0005);__ef.render();for(let i=0;i<9;i++){r.setRenderTarget(P.scene);r.clear();sync();const a=performance.now();r.render(__ef.world,__ef.camera);sync();D.push(performance.now()-a);await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[3])};return ms.size})()"""
C=[('start','#ifdef GAS\n  // bands sliding','if(uTime>-1.0) return vec3(0.2);\n'),('maps','  float seaMask=water,','if(uTime>-1.0) return sat;\n'),('city','  float iceK=0.0, newSea=0.0, deep=0.0;','if(uTime>-1.0) return sat;\n'),('near','  // deformed ground: broken rock','if(uTime>-1.0) return alb*n;\n'),('cut','  float farHotK=','if(uTime>-1.0) return alb*n;\n'),('sunlight','  // cloud shadow\n','if(uTime>-1.0) return alb*n*day;\n'),('shadow','#ifndef GAS\n  if(AIRLESS){\n  { float nightT','if(uTime>-1.0) return col;\n'),('sea','  // city lights on the night side','if(uTime>-1.0) return col;\n'),('night','  if(uSeam>0.0){','if(uTime>-1.0) return col;\n'),('lamps','  if(molten>0.0){\n    float m1','if(uTime>-1.0) return col;\n'),('craters','  if(uFireOn>0.5){\n    // spreading','if(uTime>-1.0) return col;\n'),('fire','  float frz=0.0;','if(uTime>-1.0) return col;\n'),('scars','  if(uLvN>0) lavaOver','if(uTime>-1.0) return col;\n'),('all',None,'')]
if os.environ.get('CUTS'): C=[(n,c,'if(uTime>-1.0) return alb*n*sat;\n' if n!='a' else 'if(uTime>-1.0) return sat;\n') for n,c in json.load(open(os.environ['CUTS']))]  # own places to cut: [[name, text],...]
V={'ground':(40.7,-90,0.25),'orbit':(30,10,900),'low':(46.8,-121.8,3.0),'sea':(20,-40,1.0),'30 km':(46,8,30)}
for v,(a,b,h) in V.items():
    if os.environ.get('V') and os.environ['V'] not in v: continue
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await ef("__ef.render()"); await ef(J); out=[]; last=0
    for n,c,ret in C:
        k=await ef(f"__cut({json.dumps(c)},{json.dumps(ret)})"); t=await ef("__time()"); out.append(f"{n} {t} (+{t-last})"+('' if k or not c else ' NOT FOUND')); last=t
    await ef("__cut(null)"); print(v,'|',', '.join(out))
