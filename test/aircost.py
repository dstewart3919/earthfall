import json
await steps(3)
await ef("""(()=>{const m=__ef.Post.atmo.march,s=m.fragmentShader;window.__cut=(P)=>{let k=0,t=s;for(const[a,b]of P){if(t.includes(a))k++;t=t.split(a).join(b)}m.fragmentShader=t;m.needsUpdate=true;return k};
window.__time=async()=>{const r=__ef.renderer,gl=r.getContext(),pf=new Float32Array(4),o=r.render;const run=()=>{let big=0;r.render=function(s,c){const q=s.children&&s.children[0],g=q&&q.material===m;if(g)gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);const a=performance.now();o.call(this,s,c);if(g){gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);big+=performance.now()-a}};__ef.render();r.render=o;return big};run();run();const D=[];for(let i=0;i<9;i++){D.push(run());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return +D[3].toFixed(1)};return 1})()""")
C={'as it is':[],'sum instead of table':[['if(s==1.0){ vec3 l=airToSun','if(false){ vec3 l=airToSun']],'no air at all':[['if(t1>t0){','if(false){']],'no clouds from table':[['if(uHalf>0.5 && uClouds>0.5)','if(false)']],'no cloud march':[['else if(tB>tA && o.y>0.0 && uClouds>0.5)','else if(false)']],'no eclipse':[['vec3 sL=sunAt(p,uSun); att*=sL;','vec3 sL=vec3(1.0);']],
 'nothing':[['if(uAtmoK<0.001)','if(true)']],'no wind':[['vec3 wv=wind(hp);','vec3 wv=vec3(0.0);']],'no weather':[['Wx w=wx0(hp);','Wx w; w.off=vec3(0.0);w.clear=w.pile=w.lift=0.0;']],'no fire lookup':[['vec2 ff=texture(tFire,fuv).rg;','vec2 ff=vec2(0.0);']]}
for v,(a,b,h) in {'low':(40.7,-74,0.6),'30 km':(46,8,30),'200':(10,20,200),'orbit':(30,10,900)}.items():
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); await ef("__ef.render()"); out=[]
    for n,c in C.items():
        k=await ef(f"__cut({json.dumps(c)})"); out.append(f"{n} {await ef('__time()')}"+('' if k or not c else ' (nothing matched)'))
    print(v,'|',', '.join(out))
