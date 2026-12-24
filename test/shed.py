await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
async def up(alt,n):
    await ef(f"__ef.place(38.5,-105,{alt});(()=>{{const S=__ef.Ship,u=S.pos.clone().normalize(),f=S.f.clone().addScaledVector(u,-S.f.dot(u)).normalize();__ef.face(S.pos.clone().addScaledVector(f,900).addScaledVector(u,300))}})();__ef.Ship.landed=false;__ef.Ship.throttle=1"); 
    for i in range(45): await ef("__ef.Ship.speed=.4"); await steps(1,1/30)
    await ef("__ef.settle()"); await shot(n); print(n, await ef("[__ef.Shed.Shed.ice,__ef.Shed.Shed.thin,__ef.Ship.alt]"))
await up(5,'h0'); await ef("__ef.Shed.Shed.rime=1"); await up(16,'h1'); await ef("__ef.Shed.Shed.rime=1"); await up(75,'h2'); await up(900,'h3')
S="__ef.WORLDS[10]"; await ef(f"{S}.raise()"); await ef(f"__ef.landfall({S})")
async def sunat(alt,n):
    await ef(f"(()=>{{const S=__ef.Ship,w={S},d=S.pos.clone().sub(w.C).normalize();S.pos.copy(w.C).addScaledVector(d,w.R+{alt});S.speed=0;const t=new __ef.V3(0,0,1).cross(d).normalize();__ef.face(S.pos.clone().addScaledVector(t,1e5).addScaledVector(d,-6e4))}})()"); await steps(60,1/30); await ef("__ef.settle()"); await shot(n); print(n,await ef("__ef.Shed.Shed.sun"))
await sunat(1.2e6,'h4'); await sunat(4e5,'h5'); await sunat(3e4,'h6'); await ef("document.getElementById('bView').click()"); await steps(10,1/30); await shot('h7')
