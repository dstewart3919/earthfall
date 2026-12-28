import os
P=os.environ.get('P','e'); S="__ef.WORLDS[10]"
T0=float(os.environ.get('T0','32')); T1=float(os.environ.get('T1','50')); DT=float(os.environ.get('DT','0.75'))
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.setMode('strike')"); await ef(f"__ef.look({S})"); await steps(10); await ef("__ef.Star.debug.end()")
await steps(round(T0*30),1/30); t=T0; i=0
while t<=T1+1e-6:
    await steps(1,.001); await shot(f'{P}{i:02d}'); i+=1; await steps(round(DT*30),1/30); t+=DT
print(i,'frames', await ef(f"JSON.stringify([{S}.state.phase,{S}.G])"))
