import json, os
# the same views, drawn the same way, for comparing two builds (P: prefix) and their times. ONLY: part of a name
P=os.environ.get('P','n_'); ONLY=os.environ.get('ONLY','')
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("(()=>{let q=7;Math.random=()=>{q=(q*1664525+1013904223)%4294967296;return q/4294967296};return 1})()") # a new material takes a random number for its name: start the row again, or two builds get other weather
await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
T="""(async()=>{const gl=__ef.renderer.getContext(),px=new Uint8Array(4);const one=()=>{const a=performance.now();__ef.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return performance.now()-a};for(let i=0;i<3;i++)one();const D=[];for(let i=0;i<9;i++){D.push(one());await new Promise(f=>setTimeout(f,0))}D.sort((a,b)=>a-b);return Math.round(D[2])})()"""
V=[('e_low',0,40.7,-74,0.6),('e_hills',0,46.8,-121.8,4),('e_alps',0,46,8,9),('e_sahara',0,23,10,1.2),('e_30',0,46,8,30),('e_200',0,10,20,200),('e_orbit',0,30,10,900),('e_sea',0,20,-40,1),('e_high',0,0,0,9000),('e_night',0,30,150,300),('e_dusk',0,35,65,12),('e_dusk2',0,35,-150,40),
 ('m_low',1,5,20,1),('m_40',1,5,20,40),('m_orb',1,5,20,900),('r_low',2,-10,-60,1),('r_40',2,-10,-60,40),('r_orb',2,-10,-60,1500),('v_low',4,0,10,2),('v_80',4,0,10,80),('v_orb',4,0,10,2500),('h_low',3,0,10,2),('j_orb',5,10,20,9000),('s_orb',6,10,20,9000)]
seen=set()
for n,w,la,lo,h in V:
    if ONLY and ONLY not in n: continue
    if w and w not in seen: await ef(f"__ef.raise({w})"); seen.add(w)
    if (await ef("__ef.Ship.at===__ef.WORLDS[%d]"%w)) is False: await ef(f"(__ef.landfall(__ef.WORLDS[{w}],null),1)"); await steps(2,0.001)
    await ef(f"(()=>{{__ef.place({la},{lo},{h},__ef.WORLDS[{w}]);const S=__ef.Ship,q=S.at,u=S.pos.clone().sub(q.C).normalize();let f=new __ef.V3(0,0,1).cross(u).normalize();if({w}==0||{w}>0)f=f.addScaledVector(u,-0.22).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();__ef.state.t=100;return 1}})()")
    await steps(1,0.0001); await ef("__ef.settle()"); await steps(1,0.0001); await ef("(__ef.state.t=100,__ef.state.shake=0,1)"); await steps(1,0.00001)
    await shot(P+n); print(n,await ef(T),'ms')

print('air:',await ef('__ef.airInfo?JSON.stringify(__ef.airInfo):0'))
