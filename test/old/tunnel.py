MK="(function(w,o,d,core){const V=__ef.V3,D=w.Deform,R=6371;o=new V(...o);d=new V(...d).normalize();o.addScaledVector(d,-o.dot(d));const c=D.drill(o,d,300,core?-Math.sqrt(3185*3185-o.lengthSq()):Math.sqrt(R*R-o.lengthSq()),__ef.state.t);c.core=core?3185:0;const t=w.ground.addTunnel(c);w.ground.reachTunnel(t,core?c.s1:1e8);return c})"
GO="(function(w,c,off,tilt){const V=__ef.V3,S=__ef.Ship,L=Math.sqrt(6371*6371-c.ox**2-c.oy**2-c.oz**2),k=-L-700,p=new V(c.ox+c.x*k+off,c.oy+c.y*k,c.oz+c.z*k),t=new V(c.ox-c.x*L*.9,c.oy-c.y*L*.9,c.oz-c.z*L*.9+tilt);w.toWorld(p,S.pos);S.at=w;S.landed=false;S.auto=null;S.speed=0;__ef.face(w.toWorld(t,new V()));S.throttle=1})"
S="JSON.stringify([+__ef.Ship.speed.toFixed(1),__ef.Ship.regime(),__ef.Ship.sh&&[Math.round(__ef.Ship.sh.k),Math.round(__ef.Ship.sh.d),__ef.Ship.sh.inside],Math.round(__ef.Ship.alt),__ef.Ship.landed])"
await steps(3)
for name,wi,o,d,core,off,tilt,stick in [('chord',0,[4000,0,900],[0,1,.3],'false',60,120,0),('core',0,[900,0,0],[0,1,0],'true',0,0,0),('moon chord',1,[0,0,4200],[1,.4,0],'false',0,0,0),('shove the stick',0,[-4200,300,0],[.1,1,.2],'false',0,0,.5)]:
    await ef("(function(){window.W=__ef.WORLDS[%d];window.C=%s(W,%s,%s,%s);%s(W,C,%d,%d)})()"%(wi,MK,o,d,core,GO,off,tilt))
    print('==',name); t=0; done=None
    for i in range(60):
        if stick: await ef("__ef.Ship.stick.x=(%d%%4==1)?%f:0"%(i,stick))
        await steps(60); t+=1
        if i in(1,4,8,14,20) : print(t,await ef(S))
        if name=='chord' and i==8: await ef('__ef.settle()'); await shot('t1')
        sh=await ef('!!(__ef.Ship.sh&&__ef.Ship.sh.inside)')
        if sh: done=False
        elif done is False: done=True; print('out after',t,'s',await ef(S)); break
        if name=='core' and i==32: break
    if name=='chord': await ef('__ef.settle()'); await steps(1); await shot('t2')
    if name=='core':
        print('at bottom',await ef(S)); await shot('t3'); await ef("__ef.auto('return')"); t=0
        for i in range(200):
            await steps(60); t+=1
            if i in(3,8): print('return',t,await ef(S))
            if await ef('__ef.Ship.landed'): break
        print('home after',t,await ef(S))
    await ef("__ef.Ship.stick.x=0")
