# fly to the sun by hand of the autopilot; time a frame at several heights
S="__ef.WORLDS[10]"; T="(()=>{const g=__ef.renderer.getContext(),b=new Uint8Array(4);let m=1e9;for(let i=0;i<4;i++){const t=performance.now();__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);m=Math.min(m,performance.now()-t)}return Math.round(m)})()"
await steps(3); await ef("__ef.place(20,-74,600)"); await steps(3); print('earth orbit ms',await ef(T)); await ef("__ef.auto('sun')")
n=0
while n<260 and await ef("__ef.Ship.auto")=='sun': await steps(100,1/20); await pg.wait_for_timeout(5); n+=1
print('arrived after s',n*5,await ef("JSON.stringify([__ef.Ship.regime(),Math.round(__ef.Ship.alt)])")); await shot('y0'); print('far ms',await ef(T))
for alt,nm in [(2e5,'y1'),(2e4,'y2'),(2500,'y3')]:
    await ef(f"(()=>{{const e=__ef,s=e.Ship,c={S}.C,d=s.pos.clone().sub(c).normalize();s.pos.copy(c).addScaledVector(d,695700+{alt});s.speed=0;s.throttle=0;const n=new e.V3(0,0,1).addScaledVector(d,-d.z).normalize();window.T=s.pos.clone().addScaledVector(n,1e4).addScaledVector(d,-4e3);s.snapCamera();e.face(T)}})()"); await steps(1); await ef("__ef.face(T)"); await steps(20,1/30); await shot(nm); print(alt,'ms',await ef(T))
