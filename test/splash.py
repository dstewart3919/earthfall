# hits on the sea and under it, and the ship going in. OUT=prefix, MODE=blast|charge|plunge|under|rise, M: metres, DEEP: m, LAT/LON
import os
O=os.environ.get('OUT',''); LA=os.environ.get('LAT','27'); LO=os.environ.get('LON','-79'); H=os.environ.get('HOUR','32'); MODE=os.environ.get('MODE','blast'); M=os.environ.get('M','40'); D=os.environ.get('DEEP','40'); A=os.environ.get('ALT','0.07')
T=[float(x) for x in os.environ.get('T','0.15,0.5,1,1.8,3,5').split(',')]
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-("+LO+")-"+H+")%360)+360)%360)/360;return 1})()"); await steps(2)
await ef("""(()=>{__ef.place(LAT,LON,ALT,__ef.WORLDS[0]);const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().cross(e);window.__f=e.multiplyScalar(Math.cos(1.2)).addScaledVector(n,Math.sin(1.2));__ef.face(S.pos.clone().addScaledVector(__f,900).addScaledVector(u,TILT*900));S.landed=false;S.snapCamera();return 1})()""".replace('LAT',LA).replace('LON',LO).replace('ALT',A).replace('TILT','-0.55' if MODE in('plunge','under','rise','subfire') else '-0.3' if MODE=='fire' else '-0.06'))
await steps(70,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),2500))"); await steps(20,1/30); await ef("(__ef.settle(),1)")
for i in range(12):
    if await ef('__ef.WORLDS[0].Surf.near')>=1: break
    await steps(15,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),400))")
if not os.environ.get('UI'): await ef("(()=>{const s=document.createElement('style');s.textContent='body>*:not(canvas){visibility:hidden!important}';document.head.append(s);return 1})()")
state="(()=>{const S=__ef.Ship,W=__ef.WORLDS[0];return JSON.stringify({sub:S.sub,alt:+(S.alt*1000).toFixed(1),h:+((S.pos.length()-6371)*1000).toFixed(1),v:+(S.speed*1000).toFixed(0),deep:+W.Surf.deep.toFixed(1),near:+W.Surf.near.toFixed(2),live:W.Surf.fx.Spume.live,where:S.regime()})})()"
if MODE in('blast','charge'):
    await ef(f"(()=>{{const S=__ef.Ship,W=__ef.WORLDS[0],d=S.pos.clone().addScaledVector(__f,{os.environ.get('AHEAD','0.16')}).addScaledVector(S.r,-0.055).normalize();"+(f"W.Surf.fx.blast(d,{M});" if MODE=='blast' else f"W.Surf.fx.charge(d,{M},{D});")+"return 1})()")
elif MODE!='fire':
    await ef("(__ef.Ship.throttle=1,1)")
HOLD=[float(x) for x in os.environ.get('HOLD','9,0').split(',')]
t=0
for i,x in enumerate(T):
    n=max(1,round((x-t)*30)); t0=t; t=x
    for k in range(n):
        if MODE in('under','rise','subfire') and x>1.2: await ef("(()=>{const S=__ef.Ship,u=S.pos.clone().normalize();if(!S.sub||S.pos.length()>6371-0.16)return 0;const g=__f.clone().addScaledVector(u,-__f.dot(u)).normalize().addScaledVector(u,"+('-0.02' if MODE=='under' else '-0.35' if MODE=='subfire' else '0.6')+").normalize();S.stick.y=0;__ef.face(S.pos.clone().addScaledVector(S.f.clone().lerp(g,0.06),900));return 1})()")
        if MODE in('fire','subfire'): await ef('(__ef.Blasters.Blaster.hold(%s),1)'%('true' if HOLD[0]<=t0+k/30<HOLD[1] else 'false'))
        await steps(1,1/30)
    await shot(f'sp{O}{i}'); print(x,await ef(state))
