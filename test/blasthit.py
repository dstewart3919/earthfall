# a blaster hit seen close: the spot of the 28 Dec phone recording (New York, 469 m up, hovering), the bay, open land, the moon. S=ny,bay,land,moon,mars. Pictures bh_*
import os
await ef('__ef.warm.then(()=>1)'); await steps(3)
S=os.environ.get('S','ny,bay').split(',')
async def look(lat,lon,alt,dip,w=0):
    await ef(f"""(()=>{{__ef.place({lat},{lon},{alt},__ef.WORLDS[{w}]);const S=__ef.Ship,W=__ef.WORLDS[{w}];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,{dip}).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=0;S.snapCamera();return 1}})()"""); await steps(2)
    if w==0: await ef("new Promise(r=>setTimeout(()=>r(1),3000))"); await steps(8) # the sharp map
    await ef("(__ef.settle(),1)"); await steps(2)
async def one(n,shots,fire,end):
    await ef("(__ef.Blasters.Blaster.hold(true),1)"); t=0;k=0;off=False
    while k<len(shots):
        await steps(1,1/30); t+=1/30
        if t>=fire and not off: off=True; await ef("(__ef.Blasters.Blaster.hold(false),1)")
        if t>=shots[k]: await shot(f'bh_{n}{k}'); k+=1
    await steps(int(end*30),1/30); await ef("(__ef.Ship.at.ground.settle&&__ef.Ship.at.ground.settle(),1)"); await steps(2); await shot(f'bh_{n}Z')
    print(n,await ef("JSON.stringify((F=>F?{squares:F.list.map(f=>[+(f.km*1000).toFixed(1),f.craters.length]),spots:F.spots.map(c=>+(c.r*1000).toFixed(0))}:0)(__ef.Ship.at.ground.Fields))"),await ef("JSON.stringify([__ef.Ship.at.Deform.list.filter(c=>c.tiny).map(c=>[!!c.sea,+c.r.toFixed(3),+c.depth.toFixed(3),+(c.lim||0).toFixed(2)])])"))
L=[.3,.4,.5,.65,.9,1.3,2.2,3.2]
if 'ny' in S: await look(40.75,-73.95,.469,-.32); await one('ny',L,2.0,5)
if 'bay' in S: await look(40.52,-73.98,.469,-.32); await one('bay',L,2.0,3)
if 'land' in S: await look(38,-109,.6,-.32); await one('land',L,.2,4)
if 'moon' in S: await ef("__ef.raise(1)"); await look(5,20,.6,-.35,1); await one('moon',L,2.0,3)
if 'mars' in S: await ef("__ef.raise(2)"); await look(5,20,.6,-.35,2); await one('mars',L,2.0,3)
if 'cost' in S:  # firing at one spot: drawing time of a frame, trigger held and not, in turns
    await look(40.75,-73.95,.469,-.32)
    print('cost',await ef("""(()=>{const g=document.querySelector('canvas').getContext('webgl2'),b=new Uint8Array(4),T=[];for(const on of [0,1,0,1]){__ef.Blasters.Blaster.hold(!!on);for(let i=0;i<60;i++)__ef.step(1,1/30);const a=[];for(let i=0;i<12;i++){const t=performance.now();__ef.step(1,1/30);__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,b);a.push(performance.now()-t)}a.sort((x,y)=>x-y);T.push([on,+a[6].toFixed(1)])}__ef.Blasters.Blaster.hold(false);return JSON.stringify(T)})()"""))
async def near(n,back,up,k,dip=-.45,vis=True):  # stand beside the last hole. back, up: in its own radii
    r=await ef(f"""(()=>{{const S=__ef.Ship,W=S.at,F=W.ground.Fields,c=F.spots[0],V=__ef.V3,u=new V(c.x,c.y,c.z),e=new V(0,0,1).cross(u).normalize(),n=u.clone().cross(e),d=u.clone().addScaledVector(n,-c.r*{back}/6371).addScaledVector(e,c.r*{back}*.35/6371).normalize(),h=(6371+W.ground.groundAt(d))*W.s+c.r*{up}*W.s;const p=W.toWorld(d.multiplyScalar(h/W.s),new V());S.pos.copy(p);S.landed=false;S.speed=0;S.throttle=0;const t=W.toWorld(u.clone().multiplyScalar(6371+W.ground.groundAt(u)),new V());__ef.face(t);S.speed=0;S.snapCamera();return [c.r,F.list[0].cells.H.reduce((a,v,i)=>i%2?a:Math.min(a,v),0),F.list[0].cells.H.reduce((a,v,i)=>i%2?a:Math.max(a,v),0),F.list[0].km]}})()""")
    await steps(3); await ef("(__ef.settle(),1)"); await steps(2); await ef("(__ef.settle(),1)"); await steps(1); await shot(f'bh_{n}{k}'); return r
if 'close' in S:
    await look(40.75,-73.95,.469,-.32); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(int(os.environ.get('SH','14')),1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(180,1/30)
    print('close',await near('close',7,3.2,1)); await near('close',3.6,2.2,3); await near('close',2.2,1.2,5); await steps(200,1/30); await near('close',5,5,6)
if 'noon' in S:
    await look(24,-105+float(os.environ.get('LO','0')),.6,-.32); print('sun',await ef("(()=>{const W=__ef.Ship.at;return W.sun.dot(__ef.Ship.pos.clone().sub(W.C).normalize())})()")); await one('noon',L,1.2,4)
if 'dland' in S:
    await look(38,-109,.6,-.32); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(14,1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(12,1/30); await near('dland',5,3,1); await steps(20,1/30); await shot('bh_dland3'); await steps(40,1/30); await shot('bh_dland5'); await steps(200,1/30); await shot('bh_dland6'); await near('dland',2.6,1.4,7)
if 'gaps' in S:
    await look(38,-109,.6,-.32); await shot('bh_gaps0'); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(14,1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(150,1/30); await ef("(__ef.settle(),1)"); await steps(2); await shot('bh_gaps1')
    if '__' : print(await ef("JSON.stringify((()=>{const o={};__ef.Ship.at.ground.group.traverse(m=>{if(m.isMesh&&m.visible&&m.geometry.boundingSphere){const k=Math.round(m.geometry.boundingSphere.radius*1000);o[k]=(o[k]||0)+1}});return o})())"))
if 'same2' in S:
    await look(38,-109,.6,-.32); await shot('bh_s0'); await steps(100,1/30); await shot('bh_s1'); print('before',await ef("JSON.stringify([__ef.Ship.at.ground.U.uScar.value,__ef.Ship.at.ground.U.uFireOn.value,__ef.Ship.at.ground.U.uTe.value,__ef.Ship.at.ground.U.uShC.value])"))
    await ef("__ef.Ship.at.Deform.add(new __ef.V3(0,0,1),1,.2,0),1"); await steps(3); await shot('bh_s2')
    await ef("(__ef.settle(),1)"); await steps(100,1/30); await shot('bh_s3')
if 'same3' in S:
    await ef("""(()=>{window.snap=()=>{const U=__ef.here().ground.U,o={};for(const k in U){const v=U[k].value;o[k]=v&&v.isTexture?v.uuid.slice(0,6)+':'+v.version:JSON.stringify(v)}return o};
    window.px=(sw)=>{const r=__ef.renderer,g=r.getContext(),P=__ef.Post,W=P.scene.width,H=P.scene.height;__ef.render();const G=__ef.here().ground,ms=[];G.group.traverseVisible(m=>{if(m.isMesh)ms.push(m)});const keep=ms.map(m=>m.material);if(sw)ms.forEach((m,i)=>{const F=[G.material,G.quick],a=F.indexOf(keep[i]),b=G.slim.indexOf(keep[i]);if(a>=0)m.material=G.slim[a];else if(b>=0)m.material=F[b]});r.setRenderTarget(P.scene);r.clear();r.render(__ef.world,__ef.camera);const b=new Float32Array(200*100*4);g.readPixels(W/2-100,H*0.3|0,200,100,g.RGBA,g.FLOAT,b);ms.forEach((m,i)=>m.material=keep[i]);let s=[0,0,0];for(let i=0;i<b.length;i+=4)for(let q=0;q<3;q++)s[q]+=b[i+q]/20000;return JSON.stringify({c:s.map(v=>+v.toFixed(3)),n:ms.length,m:keep.map(k=>[G.material,G.quick,...G.slim].indexOf(k)).join('').slice(0,40)})};return 1})()""")
    await look(38,-109,.6,-.32); await steps(60,1/30)
    print('before',await ef("px(0)"),'swapped',await ef("px(1)")); await ef("(window.A=snap(),1)")
    await ef("__ef.Ship.at.Deform.add(new __ef.V3(0,0,1),1,.2,0),1"); await steps(1); print('after1',await ef("px(0)"),'swapped',await ef("px(1)"))
    await steps(2); print('after3',await ef("px(0)"),'swapped',await ef("px(1)"))
    print(await ef("(()=>{const B=snap(),o={};for(const k in B)if(A[k]!==B[k])o[k]=[String(A[k]).slice(0,60),String(B[k]).slice(0,60)];return Object.keys(o).join(' ')})()"))
    for k in ['uCrN','uShC.w','uCr0','uMp','uScar','uWnN']:
        print(k,await ef("(()=>{const U=__ef.here().ground.U,k='"+k+"';let v;if(k=='uShC.w'){v=U.uShC.value.w;U.uShC.value.w=0}else if(k=='uCr0'){v=U.uCr.value[0].w;U.uCr.value[0].w=0}else{if(!U[k])return 'none';v=U[k].value;if(typeof v!='number')return 'obj '+JSON.stringify(v).slice(0,80);U[k].value=0}const o=px(0);if(k=='uShC.w')U.uShC.value.w=v;else if(k=='uCr0')U.uCr.value[0].w=v;else U[k].value=v;return o})()"))
if 'dash' in S:
    await look(38,-109,.6,-.32); await ef("new Promise(r=>setTimeout(()=>r(1),6000))"); await steps(60,1/30); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(14,1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(200,1/30); await ef("(__ef.settle(),1)"); await steps(2); await shot('bh_d0')
    await ef("(__ef.Ship.at.ground.group.traverse(m=>{if(m.isMesh&&m.geometry.index){m.userData.dr=m.geometry.drawRange.count;m.geometry.setDrawRange(0,32*32*6)}}),1)"); await steps(1,1e-4); await shot('bh_d1')
if 'dash' in S:
    await ef("(__ef.Ship.at.ground.group.traverse(m=>{if(m.isMesh&&m.geometry.index)m.geometry.setDrawRange(0,Infinity)}),1)")
    R="""((a,b,v)=>{const G=__ef.here().ground;let n=0;for(const m of [G.material,G.quick]){const k=v?'vertexShader':'fragmentShader';m._o=m._o||{};if(m._o.f){m.fragmentShader=m._o.f;m.vertexShader=m._o.v}else{m._o={f:m.fragmentShader,v:m.vertexShader}}if(m[k].includes(a))n++;m[k]=m[k].replace(a,b);m.needsUpdate=true}return n})"""
    for i,(a,b,v) in enumerate([('gShade*=sh;','',0),('N=normalize(N+(X*s.x+Z*s.y)','N=normalize(N+0.0*(X*s.x+Z*s.y)',0),('*wnLift(','*0.0*wnLift(',1),('if(i<0) return;','if(i<0) return; if(max(abs(q.x),abs(q.y))>39.0){ gShade=3.0; return; }',0)]):
        print(i,await ef(R+f"({a!r},{b!r},{v})")); await steps(1,1e-4); await shot(f'bh_d{i+1}')
if 'step' in S:
    await look(24,-105,.6,-.32); await ef("(__ef.Blasters.Blaster.hold(true),1)"); await steps(14,1/30); await ef("(__ef.Blasters.Blaster.hold(false),1)"); await steps(150,1/30); await near('step',4,3,0,-.7,False); await near('step',7,3,1)
    await ef("(()=>{const G=__ef.here().ground;for(const m of [G.material,G.quick])m.wireframe=true;return 1})()"); await steps(1,1e-4); await shot('bh_step2')
