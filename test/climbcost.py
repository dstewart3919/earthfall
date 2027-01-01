# each pass of the picture, timed at many heights from the ground to space: ALTS=km,...  AT=lat,lon
import os,json
la,lo=[float(x) for x in os.environ.get('AT','46.6,6.6').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)")
await ef(f"(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-50)%360)+360)%360)/360;return 1}})()"); await steps(2)
for h in [float(x) for x in os.environ.get('ALTS','0.3,3,12,40,90,160,400,1200,4000,20000').split(',')]:
    dip=os.environ.get('DIP') or str(min(1.2,0.15+0.25*(h**0.25)))
    await ef(f"""(()=>{{const W=__ef.WORLDS[0];__ef.place({la},{lo},{h});__ef.Ship.landed=false;const S=__ef.Ship,V=__ef.THREE.Vector3;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,-1000*{dip}));S.snapCamera();return 1}})()"""); await steps(4); await ef("__ef.settle()"); await pg.wait_for_timeout(300)
    for k in range(int(os.environ.get('FR','45'))): await ef("(__ef.render(),1)")
    if os.environ.get('TRI'): print(h,await ef("(()=>{const r=__ef.renderer,i=r.info;i.autoReset=false;i.reset();__ef.render();const o=[i.render.calls,i.render.triangles,i.memory.textures,i.memory.geometries];i.autoReset=true;return JSON.stringify(o)})()"))
    r=await ef("""(()=>{const r=__ef.renderer,g=r.getContext(),px=new Float32Array(4),P=__ef.Post,o=r.render.bind(r),M=new Map(),nm=new Map();for(const k in P){const m=P[k];if(m&&m.isMaterial)nm.set(m,k)}for(const k in P.atmo)nm.set(P.atmo[k],'air:'+k);for(const k in P.final)nm.set(P.final[k],'final:'+k);
    const b8=new Uint8Array(4);const sync=()=>{const t=r.getRenderTarget();const f=t&&t.texture&&t.texture.type!==1009;if(t&&t.isWebGLRenderTarget&&t.textures.length<9)g.readPixels(0,0,1,1,g.RGBA,f?g.FLOAT:g.UNSIGNED_BYTE,f?px:b8);else g.finish()};
    const T=[];for(let i=0;i<7;i++){const L={};let last=performance.now();r.render=(s,c)=>{sync();const t=performance.now();o(s,c);sync();const m=s.children&&s.children.length===1&&s.children[0].material;let k=m&&nm.get(m)||(s===__ef.world?'WORLD':s.isScene?'scene':'group');L[k]=(L[k]||0)+performance.now()-t};const a=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b8);L.ALL=performance.now()-a;T.push(L)}
    r.render=o;const O={};for(const k in T[3])O[k]=+T.map(x=>x[k]||0).sort((a,b)=>a-b)[3].toFixed(1);return JSON.stringify(O)})()"""); print(h,r,flush=True)

    if os.environ.get('OUT'): await shot(f"{os.environ['OUT']}_{h:g}")
