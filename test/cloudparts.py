import json
await steps(3)
await ef("""(()=>{const m=__ef.Post.cloud,s=m.fragmentShader;window.__cut=(P)=>{let k=0,t=s;for(const[a,b]of P){if(t.includes(a))k++;t=t.split(a).join(b)}m.fragmentShader=t;m.needsUpdate=true;return k};
window.__time=async()=>{const r=__ef.renderer,gl=r.getContext(),pf=new Float32Array(4),o=r.render;const run=()=>{let big=0;r.render=function(s,c){const q=s.children&&s.children[0],g=q&&q.material===m;if(g)gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);const a=performance.now();o.call(this,s,c);if(g){gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);big+=performance.now()-a}};__ef.render();r.render=o;return big};run();run();const D=[];for(let i=0;i<9;i++){D.push(run());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return +D[3].toFixed(1)};return 1})()""")
C={'as it is':[],'cover once a ray':[['cloudQuick(normalize(p),wv,w,pre)','cloudQuick(hp,wv,w,pre)']],'no relief':[['if(gFar>0.01){','if(false){']],'no sun taps':[['for(int j=0;j<','for(int j=99;j<']],'no fine':[['if(fine>0.0','if(false']],'no march':[['float T=1.0, tw=0.0','return; float T=1.0, tw=0.0']]}
for v,(a,b,h) in {'low':(46,8,6),'30 km':(46,8,30),'200':(10,20,200),'600':(10,20,600)}.items():
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await ef("__ef.render()"); out=[]
    for n,c in C.items():
        k=await ef(f"__cut({json.dumps(c)})"); out.append(f"{n} {await ef('__time()')}"+('' if k or not c else ' (nothing matched)'))
    print(v,'|',', '.join(out))
