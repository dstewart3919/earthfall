MK="(function(w,o,d,core){const V=__ef.V3,D=w.Deform,R=6371;o=new V(...o);d=new V(...d).normalize();o.addScaledVector(d,-o.dot(d));const c=D.drill(o,d,300,core?-Math.sqrt(3185*3185-o.lengthSq()):Math.sqrt(R*R-o.lengthSq()),__ef.state.t);c.core=core?3185:0;const t=w.ground.addTunnel(c);w.ground.reachTunnel(t,core?c.s1:1e8);return c})"
GO="(function(w,c,off,tilt){const V=__ef.V3,S=__ef.Ship,L=Math.sqrt(6371*6371-c.ox**2-c.oy**2-c.oz**2),k=-L-700,p=new V(c.ox+c.x*k+off,c.oy+c.y*k,c.oz+c.z*k),t=new V(c.ox-c.x*L*.9,c.oy-c.y*L*.9,c.oz-c.z*L*.9+tilt);w.toWorld(p,S.pos);S.at=w;S.landed=false;S.auto=null;S.speed=0;__ef.face(w.toWorld(t,new V()));S.throttle=1})"
S="JSON.stringify([+__ef.Ship.speed.toFixed(1),__ef.Ship.regime(),__ef.Ship.sh&&[Math.round(__ef.Ship.sh.k),Math.round(__ef.Ship.sh.d),__ef.Ship.sh.inside],Math.round(__ef.Ship.alt),__ef.Ship.landed])"
P="(function(x,y){const c=__ef.camera,v=new __ef.V3(x,y,.5).unproject(c).sub(c.position).normalize(),w=__ef.here();return w.end.pick(w.eye,v)})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.55; __ef.Destroy.orbit.pitch=0.0; __ef.Destroy.orbit.dist=6371*2.9"); await steps(3)
await ef("__ef.fire('drill',"+P+"(0.05,0.05))"); await steps(150); await ef("__ef.fire('drill',"+P+"(-0.3,0.3))"); await steps(150)
await ef("__ef.setMode('flight'); window.W=__ef.WORLDS[0]; window.C=W.Deform.tunnels[0];"+GO+"(W,C,0,0)"); await pg.keyboard.down('ShiftLeft'); await steps(700); await ef('__ef.settle()'); await steps(1); await shot('t1'); print(await ef(S)); await steps(400); await shot('t2'); print(await ef(S))
await ef("window.C=W.Deform.tunnels[1];"+GO+"(W,C,0,0)"); worst=0
for i in range(60):
    k='KeyD' if i%4<2 else 'KeyW'
    if i>3: await pg.keyboard.down(k)
    await steps(30); await pg.keyboard.up(k); await steps(20)
    r=await ef("__ef.Ship.sh&&[__ef.Ship.sh.k,__ef.Ship.sh.d,__ef.Ship.sh.inside,__ef.Ship.speed]")
    if r and r[2]: worst=max(worst,r[1])
    if i%6==0: print(await ef(S))
    if i==12: await shot('t3')
    if i>10 and not (r and r[2]): break
print('widest',worst,await ef(S)); await pg.keyboard.up('ShiftLeft')
