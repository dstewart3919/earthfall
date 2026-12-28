MK="(function(w,o,d,core){const V=__ef.V3,D=w.Deform,R=6371;o=new V(...o);d=new V(...d).normalize();o.addScaledVector(d,-o.dot(d));const c=D.drill(o,d,300,core?-Math.sqrt(3185*3185-o.lengthSq()):Math.sqrt(R*R-o.lengthSq()),__ef.state.t);c.core=core?3185:0;const t=w.ground.addTunnel(c);w.ground.reachTunnel(t,core?c.s1:1e8);return c})"
GO="(function(w,c,off,tilt){const V=__ef.V3,S=__ef.Ship,L=Math.sqrt(6371*6371-c.ox**2-c.oy**2-c.oz**2),k=-L-700,p=new V(c.ox+c.x*k+off,c.oy+c.y*k,c.oz+c.z*k),t=new V(c.ox-c.x*L*.9,c.oy-c.y*L*.9,c.oz-c.z*L*.9+tilt);w.toWorld(p,S.pos);S.at=w;S.landed=false;S.auto=null;S.speed=0;__ef.face(w.toWorld(t,new V()));S.throttle=1})"
S="JSON.stringify([+__ef.Ship.speed.toFixed(1),__ef.Ship.regime(),__ef.Ship.sh&&[Math.round(__ef.Ship.sh.k),Math.round(__ef.Ship.sh.d),__ef.Ship.sh.inside],Math.round(__ef.Ship.alt),__ef.Ship.landed])"
await steps(3)
for off in (0.6,1.2):
    await ef("window.W=__ef.WORLDS[0];window.C=%s(W,[4000,0,900],[0,1,.3],false);%s(W,C,0,0)"%(MK,GO))
    await ef("(function(){const S=__ef.Ship,c=C;S.pos.set(c.ox,c.oy,c.oz);S.sh=null;const v=new __ef.V3(c.x,c.y,c.z).applyAxisAngle(new __ef.V3(1,0,0),%f);__ef.face(S.pos.clone().add(v))})()"%off)
    await pg.keyboard.down('KeyW'); worst=0
    for i in range(40):
        if i==8: await pg.keyboard.up('KeyW')
        await steps(10); r=await ef("__ef.Ship.sh&&[__ef.Ship.sh.d,__ef.Ship.sh.inside]")
        if r and r[1]: worst=max(worst,r[0])
        if i%8==0: print(off,await ef(S))
    print('widest',round(worst)); await steps(900); print('later',await ef(S))
await ef("window.C=%s(W,[900,0,0],[0,1,0],true);__ef.WORLDS[0].ground.capTunnel(__ef.WORLDS[0].ground.group.children.find(g=>g.isGroup).children.slice(-1)[0],__ef.Destroy.coreView?__ef.Destroy.coreView():new __ef.THREE.MeshBasicMaterial());%s(W,C,0,0)"%(MK,GO)); await steps(1500); print('core',await ef(S))
