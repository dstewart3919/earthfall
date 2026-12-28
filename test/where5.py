import json
# how a frame divides, by view: whole frame, and with each piece left out
T="""(async(n)=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{__ef.step(1,0.0005);const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<2;i++)one();const D=[];for(let i=0;i<7;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[3])})()"""
I="""(()=>{const i=__ef.renderer.info.render;__ef.renderer.info.autoReset=false;__ef.renderer.info.reset();__ef.render();const o=[i.calls,i.triangles];__ef.renderer.info.autoReset=true;return o})()"""
P="""(async()=>{const r=__ef.renderer,gl=r.getContext(),px=new Uint8Array(4),o=r.render,S=new Map();const pf=new Float32Array(4);const sync=()=>{if(r.getRenderTarget())gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);else gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};r.render=function(s,c){sync();const a=performance.now();o.call(this,s,c);const t=this.getRenderTarget();try{sync();gl.finish()}catch(e){}const m=s.children&&s.children.length==1&&s.children[0].material?(s.children[0].material.fragmentShader||'').length+'ch':'scene'+(s.children?s.children.length:'');const k=m+' '+(t?t.width+'x'+t.height:'screen');S.set(k,(S.get(k)||0)+performance.now()-a)};for(let i=0;i<4;i++){__ef.step(1,0.0005);__ef.render()}r.render=o;return [...S].map(([k,v])=>[k,Math.round(v/4)]).sort((a,b)=>b[1]-a[1]).slice(0,9)})()"""
await steps(3)
async def m(n): print(n,await ef(T),'ms',await ef(I),json.dumps(await ef(P)))
await ef("(__ef.place(40.7,-74,0.6),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await m('low')
await ef("(__ef.place(40.7,-74,30),__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await m('30 km')
await ef("(__ef.place(40.7,-74,900),__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await m('orbit')
await ef("(__ef.landfall(__ef.WORLDS[24],null),1)"); await steps(4,1/30); await m('hole')
await ef("(__ef.landfall(__ef.WORLDS[10],null),1)"); await steps(4,1/30); await m('sun')
