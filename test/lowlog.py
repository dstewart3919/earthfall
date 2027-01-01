import json, os
# from the start screen: take off by hand at once, stay low, boost over sea and land; every shader built, new picture and big upload on the way
T=float(os.environ.get('T','70')); 
await ef("window.__efPace=true"); await steps(1); await pg.wait_for_timeout(int(os.environ.get("PARK","0")))
await ef("""(()=>{const gl=__ef.renderer.getContext();window.LOG=[];window.FR=0;const size=x=>x==null?0:typeof x==='number'?x:x.byteLength!==undefined?x.byteLength:(x.width||0)*(x.height||0)*4;
const at=()=>(new Error().stack||'').split('\\n').slice(3).map(s=>(s.match(/at (\\S+) .*\\/([\\w.]+:\\d+)/)||[]).slice(1).join('@')).filter(s=>s&&!/three/.test(s)).slice(0,5).join(' < ');
const w=(n,min,f)=>{const o=gl[n].bind(gl);gl[n]=(...p)=>{const a=performance.now(),r=o(...p),k=f(p);if(k>=min)LOG.push([FR,n,Math.round(k),Math.round(performance.now()-a),p.slice(3,6).filter(x=>typeof x==='number').join('x'),at()]);return r}};
w('linkProgram',0,()=>0);w('bufferData',400,p=>size(p[1])/1024);w('texSubImage2D',200,p=>size(p[p.length-1])/1024);w('texSubImage3D',200,p=>size(p[p.length-1])/1024);w('texImage2D',0,p=>size(p[p.length-1])/1024);w('texStorage2D',0,p=>p[3]*p[4]/256);w('texStorage3D',0,p=>p[3]*p[4]*p[5]/256);w('generateMipmap',0,()=>0);w('readPixels',0,()=>0);return 1})()""")
await ef("(__ef.place(%s),__ef.Ship.landed=false,__ef.Ship.throttle=1,1)"%os.environ.get('AT','40.7,-74,0.6'))
one="""(b=>{for(let i=0;i<4;i++){FR++;__ef.Ship.boost=b;__ef.step(1,1/30)}__ef.render();return JSON.stringify([__ef.Ship.alt,__ef.Ship.speed])})(%s)"""
for k in range(int(T*30/4)):
    r=json.loads(await ef(one%('true' if (k//40)%2 else 'false')))
    if r[0]>float(os.environ.get('TOPALT','3')): await ef("(__ef.place(...__ef.Ship.latlon?[__ef.Ship.latlon[0],__ef.Ship.latlon[1],0.6]:[%s]),__ef.Ship.landed=false,__ef.Ship.throttle=1,1)"%os.environ.get('AT','40.7,-74,0.6'))
    await pg.wait_for_timeout(60)
L=json.loads(await ef("JSON.stringify(LOG)")); print('GOT end',r,'events',len(L))
last=None; c=0
for e in L:
    print('E t=%.1fs %s %s KB/px %sms %s | %s'%(e[0]/30,e[1],e[2],e[3],e[4],e[5]))
