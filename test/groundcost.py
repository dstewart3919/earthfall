import json
# what the healthy ground's shader spends its time on: each piece switched off in turn
await steps(3)
J="""(()=>{const E=__ef.WORLDS[0].ground,ms=new Set();E.group.traverse(o=>{if(o.isMesh&&o.material.fragmentShader&&o.material.fragmentShader.includes('shadeGround'))ms.add(o.material)});window.__gm=[...ms].map(m=>[m,m.fragmentShader]);window.__cut=(pairs)=>{let hits=0;for(const[m,s]of __gm){let t=s;for(const[a,b]of pairs){if(t.includes(a))hits++;t=t.split(a).join(b)}m.fragmentShader=t;m.needsUpdate=true}return hits};
window.__time=async()=>{const r=__ef.renderer,gl=r.getContext(),pf=new Float32Array(4),o=r.render;let big=0,on=false;const run=()=>{big=0;r.render=function(s,c){const t=this.getRenderTarget();const g=t&&t.depthTexture&&s.children&&s.children.length>15;if(g){gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf)}const a=performance.now();o.call(this,s,c);if(g){gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,pf);big+=performance.now()-a}};__ef.step(1,0.0005);__ef.render();r.render=o;return big};run();run();const D=[];for(let i=0;i<7;i++){D.push(run());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[2])};return ms.size})()"""
print(await ef(J))
C={
 'as it is':[],
 'no parallax':[['if(pk>0.01)','if(false)']],
 'no near block':[['if(near>0.0 && water<0.5','if(false && water<0.5']],
 'no cloud shadow':[['cs*=1.0-0.55*smoothstep(0.32,0.75,cloudCover(sp,wind(sp),wx));','']],
 'no weather lookup':[['Wx wx=wxAt(sp); cs*=1.0-0.55*smoothstep(0.32,0.75,cloudCover(sp,wind(sp),wx));','']],
 'no noise in near':[['float bump=(vno(wp*3.0)*0.5+vno(wp*11.0)*0.3)','float bump=0.4'],['det*=0.8+0.4*vno(wp*0.6);','']],
 'no snow, no sand':[['sn=tri(2.0,wp*1.2,w)','sn=vec4(0.5)'],['vec4 sd=tri(sdm.x,wp*mix(sdm.y,sdm.z,fine),w);','vec4 sd=vec4(0.5);']],
 'no sea':[['if(water>0.0','if(false && water>0.0'],['if(water>0.5','if(false && water>0.5']],
 'flat colour':[['gl_FragColor=vec4(shadeGround(vUv,N,up,vP,vH,vDist,-normalize(vDir),vCut,vBurn),1.0);','gl_FragColor=vec4(0.2);']],
}
V={'low 0.6':(46.8,-121.8,3.0),'hills 2':(46.8,-121.8,6.0),'nyc 0.6':(40.7,-74,0.6),'sahara 1':(23,10,1.5),'30 km':(46,8,30),'orbit':(30,10,900),'sea 1':(20,-40,1.0)}
import os
for v,(a,b,h) in V.items():
    if os.environ.get('V') and os.environ['V'] not in v: continue
    await ef(f"(__ef.place({a},{b},{h}),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(4); await ef("__ef.settle()"); out=[]
    for n,c in C.items():
        k=await ef(f"__cut({json.dumps(c)})"); t=await ef("__time()"); out.append(f"{n} {t}"+('' if k or not c else ' (nothing matched)'))
    await ef("__cut([])"); await steps(2); await shot('gc_'+v.split()[0]); print(v,'|',', '.join(out))
