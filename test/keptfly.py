# low, fast flight with the painted land: what a frame costs all in, how much is painted, and pictures on the way
import os,json
O=os.environ.get('OUT','kf'); la,lo,h=[float(x) for x in os.environ.get('AT','46.6,6.6,1.0').split(',')]; N=int(os.environ.get('N','180'))
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef(f"""(()=>{{const W=__ef.WORLDS[0],s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-50)%360)+360)%360)/360;__ef.place({la},{lo},{h});__ef.Ship.landed=false;__ef.Ship.throttle=1;__ef.Ship.boost={os.environ.get('BOOST','false')};return 1}})()"""); await steps(4); await ef("__ef.settle()")
one="""new Promise(res=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4),S=__ef.LandCache.stats;S.points=S.draws=0;__ef.Ship.boost=%s;__ef.step(1,1/30);%s const a=performance.now();__ef.render();const b=performance.now();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const c=performance.now();setTimeout(()=>res([b-a,c-a,S.points,S.draws,__ef.Ship.alt,__ef.Ship.speed,S.strips,S.fresh,S.old,__ef.WORLDS[0].ground.U.uRvK.value.y,S.short]),6)})"""%(os.environ.get('BOOST','false'),"if(window.TURN)__ef.Ship.q.multiply(new __ef.THREE.Quaternion().setFromAxisAngle(new __ef.THREE.Vector3(0,1,0),0.02));" if os.environ.get('TURN') else '')
if os.environ.get('TURN'): await ef("window.TURN=1")
F=[]
for i in range(N):
    F.append(await ef(one))
    if i%int(os.environ.get('PICS','60'))==int(os.environ.get('PICS','60'))-1: await shot(f'{O}_{i}')
s=lambda k:sorted(f[k] for f in F); m=lambda v:v[len(v)//2]
print('frame ms mid %.0f p95 %.0f max %.0f | script %.1f max %.1f | points mid %d max %d mean %d | draws mid %d'%(m(s(1)),s(1)[int(N*.95)],s(1)[-1],m(s(0)),s(0)[-1],m(s(2)),s(2)[-1],sum(s(2))/N,m(s(3))),'alt %.2f speed %.2f'%(F[-1][4],F[-1][5]))

print('mean strips %d fresh %d old %d first level %s..%s short %d'%tuple([sum(f[k] for f in F)/N for k in (6,7,8)]+[min(f[9] for f in F),max(f[9] for f in F),sum(f[10]>0 for f in F)]))
print([(round(f[6]/1000),round(f[7]/1000),round(f[8]/1000),f[9]) for f in F[::12]])
