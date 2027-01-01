# what the shadows on the land cost in low flight: the same frames with and without, and how often each part is drawn
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef("(__ef.place(36.1,-111.5,1.2),__ef.Ship.landed=false,__ef.Ship.throttle=1,1)"); await ef("__ef.settle()")
r=await ef("""(async()=>{const L=__ef.LandShade.stats,gl=__ef.renderer.getContext(),px=new Uint8Array(4),sync=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const Sh=__ef.EARTH?0:__ef.WORLDS[0].ground.Shade,d0=[...L.drawn];const A=[],B=[],C=[],P=[];const o=Sh.draw;let ms=0,big=0;
Sh.draw=(r,e)=>{sync();const t=performance.now(),n=L.drawn[0]+L.drawn[1];o(r,e);r.getContext().flush();const f=new Float32Array(4);r.setRenderTarget(__ef.Post.lit);gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,f);const m=performance.now()-t;(L.drawn[0]+L.drawn[1]>n?(P.push(L.patches),B):A).push(m)};
for(let i=0;i<240;i++){__ef.step(1,1/60);const t=performance.now();__ef.render();sync();C.push(performance.now()-t);await new Promise(r=>setTimeout(r,4))}
Sh.draw=o;const md=x=>x.sort((a,b)=>a-b)[x.length>>1];const drawn=L.drawn.map((v,i)=>v-d0[i]);
const T=(k)=>{const v=__ef.WORLDS[0].ground.U.uLsK.value;const m=[[],[]];for(let i=0;i<11;i++)for(const q of [0,1]){if(q)delete v.x;else Object.defineProperty(v,'x',{get:()=>0,set(){},configurable:true});if(q)v.x=1;__ef.render();const t=performance.now();__ef.render();sync();m[q].push(performance.now()-t)}return m.map(md)};
return JSON.stringify({frame:md(C),idle:md(A),draw:B.length&&md(B),drawMax:Math.max(...B),frames:B.length,drawn,patches:md(P),alt:__ef.Ship.alt,speed:__ef.Ship.speed,offon:T()})})()"""); print(r)
