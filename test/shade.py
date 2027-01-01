# shadows on the land: low sun over mountains, a fresh crater, the ship over flat ground, the Moon; with and without
import os
O=os.environ.get('OUT','sd'); only=os.environ.get('ONLY','').split(',')
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("(window.face=(f,g)=>{const S=__ef.Ship,u=S.pos.clone().sub(S.at.C).normalize(),s=__ef.V3?new __ef.THREE.Vector3().copy(S.at.sun).applyQuaternion(S.at.Q):0;const a=s.addScaledVector(u,-s.dot(u)).normalize(),b=a.clone().cross(u);S.landed=false;S.speed=0;S.throttle=0;__ef.face(S.pos.clone().addScaledVector(a,100*f).addScaledVector(b,100*g).addScaledVector(u,-30))},1)")
# a place where the sun stands e degrees high, at latitude la, on side k
SUN="((la,e,w)=>{const s=w.sun;let best=null;for(let lo=-180;lo<180;lo+=0.5){const c=Math.cos(la/57.2958),d=[c*Math.cos(lo/57.2958),c*Math.sin(lo/57.2958),Math.sin(la/57.2958)],q=Math.asin(d[0]*s.x+d[1]*s.y+d[2]*s.z)*57.2958;if(!best||Math.abs(q-e)<best[1])best=[lo,Math.abs(q-e),q]}return best})"
async def go(name,what,settle=True):
    if only!=[''] and name not in only: return
    await ef(what); await steps(6)
    if settle: await ef("__ef.settle()")
    await steps(3)
    for k in range(6): await ef('__ef.render()')
    await shot(f'{O}_{name}'); await ef("(()=>{const S=__ef.Ship.at.ground.Shade;if(!S)return;const v=__ef.Ship.at.ground.U.uLsK.value;Object.defineProperty(v,'x',{get:()=>0,set(){},configurable:true});return 1})()"); await shot(f'{O}_{name}0'); await ef("(()=>{const v=__ef.Ship.at.ground.U.uLsK.value;delete v.x;v.x=1;return 1})()"); print(name,await ef("JSON.stringify([+__ef.Ship.alt.toFixed(2),__ef.Ship.at.ground.Shade&&__ef.Ship.at.ground.U.uLsK.value.toArray().map(v=>+v.toFixed(4)),__ef.Ship.at.ground.Shade&&__ef.Ship.at.ground.Shade.P.map(p=>+p.half.toFixed(3))])"),flush=True)
def at(la,lo,h,f,g,w='__ef.WORLDS[0]'): return f"(__ef.place({la},{lo},{h},{w}),face({f},{g}),1)"
EL="((la,lo,s)=>{const c=Math.cos(la/57.2958);return Math.asin(c*Math.cos(lo/57.2958)*s.x+c*Math.sin(lo/57.2958)*s.y+Math.sin(la/57.2958)*s.z)*57.2958})"
best=[]
for n,la,lo in (('everest',27.9,86.9),('andes',-32.6,-70),('peru',-9.1,-77.6),('rock',39.1,-106.4),('alps',46,7.7),('ladakh',34,77),('ecu',-1.4,-78.4),('denali',63,-151),('canyon',36.1,-112.1),('cauc',43.3,42.4),('yuk',60.6,-140),('sierra',36.6,-118.3),('altai',49.8,86.6),('kili',-3,37.3),('nz',-43.6,170.1),('nguinea',-4,137.2),('japan',36.3,137.6),('taiwan',23.5,121)):
    best.append((round(await ef(EL+f"({la},{lo},__ef.WORLDS[0].sun)"),1),n,la,lo))
print(sorted(best))
async def clock(la,lo,e):
    # run the day on until the sun stands e degrees over (la,lo), going down
    for k in range(400):
        a=await ef(EL+f"({la},{lo},__ef.WORLDS[0].sun)"); await ef("(__ef.Clock.t+=0.004,__ef.step(1),1)"); b=await ef(EL+f"({la},{lo},__ef.WORLDS[0].sun)")
        if a>=e>b: return b
if only==[''] or any(x.startswith('eve') for x in only):
    for nm,la,lo,e,h,f,g in (('eve1',-32.6,-70,7,3,0.4,1),('eve2',36.6,-118.3,6,8,-0.6,1),('eve3',27.9,86.9,9,9,0,1),('eve4',46,7.7,6,40,0,1)):
        if only==[''] or nm in only: print(nm,await clock(la,lo,e)); await go(nm,at(la,lo,h,f,g))

lit=[b for b in sorted(best) if b[0]>7]
m=lit[0]; q=lit[min(2,len(lit)-1)]; print(m,q)
for nm,b,h,f,g in (('lo',m,1.5,0.2,1),('lo2',m,6,-0.3,1),('mid',q,2,0.3,1),('mid20',q,20,0,1),('mid80',q,80,0.1,1)): await go(nm,at(b[2],b[3],h,f,g))
b=await ef(SUN+"(40,30,__ef.WORLDS[0])"); await go('flat',at(40,b[0],0.15,-1,0.4))
if only==[''] or 'hit' in only:
    await ef(at(q[2]+0.1,q[3]+0.6,2,0.2,1)); await steps(5); await ef("(__ef.fire('meteor'),1)")
    for k in range(30): await steps(20)
    await ef("__ef.settle()"); await steps(300,1/30); await go('hit',at(q[2]+0.1,q[3]+0.6,5,0.2,1)); await go('hit2',at(q[2]+0.1,q[3]+0.6,25,0.2,1))
if only==[''] or 'moon' in only:
    await ef("(async()=>{await __ef.raise(1);__ef.landfall(__ef.WORLDS[1],null);return 1})()"); await steps(10)
    b=await ef(SUN+"(-30,12,__ef.WORLDS[1])"); 
    for nm,h in (('moon',1.5),('moon30',30)): await go(nm,at(-30,b[0],h,0,1,'__ef.WORLDS[1]'))
