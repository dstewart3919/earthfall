import json
# what is left to save: script time a frame, the ship, the cloud shadow, the sun's surface, the first load
await steps(3)
J="""(async()=>{const D=[];for(let i=0;i<40;i++){const a=performance.now();__ef.step(1,1/60);D.push(performance.now()-a)}D.sort((a,b)=>a-b);return [+D[20].toFixed(2),+D[36].toFixed(2)]})()"""
await ef("""(()=>{window.__mk=(find,filt)=>{const ms=new Set();const add=o=>{const m=o.material;if(m&&m.fragmentShader&&find(m))ms.add(m)};__ef.WORLDS.forEach(w=>{w.ground&&w.ground.group.traverse&&w.ground.group.traverse(add)});__ef.Post&&0;return [...ms]};
window.__passes=async(n)=>{const r=__ef.renderer,gl=r.getContext(),pf=new Float32Array(4),px=new Uint8Array(4),o=r.render,S={};for(let k=0;k<n+1;k++){r.render=function(s,c){const t=this.getRenderTarget(),sync=()=>t?gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf):gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);sync();const a=performance.now();o.call(this,s,c);sync();if(k){const q=s.children.length>5?(s.children.length>15?'world':'ship'):'full';S[q]=(S[q]||0)+(performance.now()-a)/n}};__ef.render()}r.render=o;for(const k in S)S[k]=+S[k].toFixed(1);return S}})()""")
for v,(a,b,h) in {'low':(40.7,-74,0.6),'orbit':(30,10,900)}.items():
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await ef("__ef.render()")
    print(v,'script ms (mid, slow)',await ef(J),await ef("__passes(4)"))
    await ef("__ef.Ship.setVisible(false)"); await ef("__ef.render()"); print('  no ship',await ef("__passes(4)"),await ef("(()=>{const i=__ef.renderer.info;i.autoReset=false;i.reset();__ef.render();const t=i.render.triangles;__ef.Ship.setVisible(true);i.reset();__ef.render();const u=i.render.triangles;i.autoReset=true;return ['ship triangles',u-t]})()"))
# the sun: pieces of its shader off
await ef("(__ef.landfall(__ef.WORLDS[10],null),1)"); await steps(3,1/60)
await ef("""(()=>{const L=[];const seen=new Set();(function w(o){if(!o||seen.has(o))return;seen.add(o);if(o.material&&o.material.fragmentShader&&/hS\\(/.test(o.material.fragmentShader))L.push(o.material);(o.children||[]).forEach(w)})(__ef.scene||__ef.world||{children:[]});window.__sun=L;return L.length})()""")
print('sun, orbit',await ef("__passes(4)"),await ef("__sun.length"),await ef("Object.keys(__ef).join(' ').slice(0,900)"))
print(await ef("JSON.stringify(performance.getEntriesByType('resource').reduce((s,e)=>{const k=e.name.includes('/src/')?'code':e.name.includes('/assets/')?'assets':'other';s[k]=s[k]||[0,0];s[k][0]++;s[k][1]+=e.decodedBodySize;return s},{}))"))
