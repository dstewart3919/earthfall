# the countdown to light speed: from the ground (climb, plot, charge) and from orbit. Prints what it showed against how long was really left
import os
T=int(os.environ.get('TO','2'))
await ef('__ef.warm.then(()=>1)'); await steps(3)
for name,alt in (('ground',0),('orbit',300)):
    if alt: await ef(f"(__ef.Jump.stop(),__ef.place(20,-60,{alt}),1)"); T+=1
    await ef(f"__ef.go('jump',__ef.WORLDS[{T}])"); L=[]; t=0; shots={}
    for k in range(1100):
        await steps(1,1/20); t+=1/20
        r=await ef("[__ef.Jump.phase,document.getElementById('count').hidden,document.getElementById('countN').textContent,document.getElementById('countOf').textContent,__ef.Countdown.debug.W.shown,__ef.Ship.alt]")
        if r[0]=='tunnel': break
        L.append((t,*r))
        if r[3] not in shots and len(shots)<6: shots[r[3]]=1; await steps(6,1/20); t+=.3; await shot(f'cd_{name}_{len(shots)}')
        if k%40==39: await pg.wait_for_timeout(500)
    end=t
    for q in L[::60]+L[-1:]: print(name,f'{q[0]:5.1f}s  shown {q[3]:>5}  {q[4]:22s} really {end-q[0]:5.1f}  alt {q[6]:.1f}')
    up=[b[5]-a[5] for a,b in zip(L,L[1:]) if b[5]>a[5]+1e-6]; print(name,'went up',len(up),'times; hidden after',await ef("document.getElementById('count').hidden"))
    await steps(260,1/20)
