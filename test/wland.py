# the ground of the other worlds. P=world:lat:lon:km up:SUN hour:bearing:dip ; ...  Pictures wl_*
import os,json
await ef("__ef.warm.then(()=>1)"); await steps(3)
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
D='mars:-13:-60:2:40:90:.3;mars:18.6:-134:14:45:90:.4;mars:45:20:1:50:0:.2;venus:3:0:2:30:90:.3;moon:20:0:2:50:90:.3;moon:-43:-11:12:60:0:.45;mercury:20:40:3:50:90:.3;ceres:10:30:3:50:90:.35'
for i,q in enumerate(os.environ.get('P',D).split(';')):
    n,la,lo,h,sun,az,dip=q.split(':')
    if n=='exo': await ef("__ef.visit('TRAPPIST-1','rock')"); await steps(2)
    else: await ef(f"(async()=>{{const W=__ef.WORLDS.find(w=>w.name==='{n}');await __ef.raise(__ef.WORLDS.indexOf(W));return 1}})()"); await steps(2)
    if la[0]=='V':  # exo:V0:7:... the first of its volcanoes, from 7 km to the south
        q=json.loads(await ef(f"(()=>{{const v=__ef.WORLDS.find(w=>w.name==='{n}').ground.volc.list[{la[1:]}];return JSON.stringify([v.la,v.lo,v.top,v.name])}})()")); print(q); la=q[0]-float(lo)/111; lo=q[1]
        h=float(h)+q[2]
    if sun[0]=='D':  # D30: the sun put 30 degrees over the place, in the east
        await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{n}'),V=__ef.V3,a={la}/57.3,o={lo}/57.3,u=new V(Math.cos(a)*Math.cos(o),Math.cos(a)*Math.sin(o),Math.sin(a)),e=new V(-Math.sin(o),Math.cos(o),0),d=u.multiplyScalar(Math.sin({sun[1:]}/57.3)).addScaledVector(e,Math.cos({sun[1:]}/57.3)).normalize();W.aimSun=()=>W.sun.copy(d);return 1}})()""")
        sun='0'
    await ef(f"""(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{n}'),V=__ef.V3,S=__ef.Ship;const s=W.sun,a0=Math.atan2(s.y,s.x)*57.29578,lo={'a0-('+sun+')' if lo=='s' else lo};window.__lo=lo;__ef.place({la},lo,{h},W);
      S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),nn=W.outw?W.outw(new V(0,0,1)):new V(0,0,1),e=nn.clone().cross(u).normalize(),no=u.clone().cross(e),b={az}/57.3,f=no.multiplyScalar(Math.cos(b)).addScaledVector(e,Math.sin(b)).addScaledVector(u,-{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.snapCamera();return 1}})()""")
    await steps(40,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(30,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(8,1/30); await shot(f"wl_{os.environ.get('OUT','')}{i}")
    if os.environ.get('JS'): print(await ef(os.environ['JS'])); await steps(3,1/30); await shot(f'wl_js{i}')
    print(n,await ef(f"(()=>{{const W=__ef.WORLDS.find(w=>w.name==='{n}');return JSON.stringify([+__ef.Ship.alt.toFixed(2),+W.sun.dot(W.eye.clone().normalize()).toFixed(2),__ef.Ship.at.name])}})()"))
