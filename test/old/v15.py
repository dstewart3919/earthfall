import time
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"; cut="(function(d){const o={cut:0,rim:0,burn:0,r:0};__ef.Deform.sample(d.x,d.y,d.z,o);return Math.round(o.cut)})"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.8"); await steps(5)
await ef(W+".star("+D+"(40,-110))"); await steps(280,1/30); c0=await ef(cut+"("+D+"(40,-104))")
for i in range(3): await ef(W+".asteroid("+D+"(40,-104))"); await steps(110,1/30); print('hit',i+1,'in the basin: floor',c0,'->',await ef(cut+"("+D+"(40,-104))"))
print('aim into pit from the side: aimed-ground radius', await ef("(function(){const o=new __ef.V3().copy("+D+"(20,-60)).multiplyScalar(6371*2), t=new __ef.V3().copy("+D+"(40,-110)).multiplyScalar(6371-900).sub(o).normalize(), h=__ef.Destroy.pick(o,t); return h? [Math.round(Math.asin(h.z)*57.3),Math.round(Math.atan2(h.y,h.x)*57.3),6371-"+cut+"(h)]:null})()"))
await ef(W+".comet("+D+"(10,-120))"); await ef(W+".barrage("+D+"(25,-85))"); await steps(300,1/30); await ef('__ef.settle()'); await steps(3); await shot('v1')
for i in range(4): await ef(W+".cracker("+D+f"({0+i*8},{-60+i*10}))"); await steps(100,1/30)
while (await ef('__ef.state.phase'))=='alive': await ef(W+".antimatter("+D+"(-30,-90))"); await steps(60,1/30)
ms=[]
while (await ef('__ef.state.phase'))=='cracking':
    t=time.time(); await steps(1,1/30); ms.append(time.time()-t)
    if len(ms)==165: await shot('v2')
print('frame ms while cracking: median',round(sorted(ms)[len(ms)//2]*1000),'max',round(max(ms)*1000),'burst frame',round(ms[-1]*1000))
await steps(8,1/30); await shot('v3'); await steps(100,1/30); await shot('v4'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
await steps(450,1/30); await ef("__ef.Destroy.orbit.dist=6371*2.0"); await steps(3,1/30); await shot('v5'); await steps(700,1/30); await shot('v6'); print(await ef('JSON.stringify(__ef.Destroy.stats())'))
r=await ef("(function(){let n=0,h=null;for(let x=-0.4;x<=0.4;x+=0.04)for(let y=-0.4;y<=0.4;y+=0.04){const q=__ef.Destroy.pickPiece(__ef.eye||null,new __ef.V3(x,y,-1).normalize().applyQuaternion(__ef.camera.quaternion));if(q){n++;h=q}}window.__h=h;return n})()") if await ef("!!(__ef.eye&&__ef.camera)") else 'no hooks'
print('pick rays on pieces',r)
if r not in (0,'no hooks'): 
    b=await ef('JSON.stringify(__ef.Destroy.stats())'); await ef("__ef.Destroy.shootPiece(__h,200)"); await steps(45,1/30); await shot('v7'); print('shot',b,await ef('JSON.stringify(__ef.Destroy.stats())'))
await ef("document.getElementById('bRebuild').click()"); await steps(20,1/30); print(await ef('__ef.state.phase'))
