# the Blasters button by touch, held while the stick is held too; the cockpit; Rebuild takes the holes away; E on the keyboard; a jump stops the guns
await ef('__ef.warm.then(()=>1)'); await steps(3)
await ef("(()=>{__ef.place(38,-109,1.4);const S=__ef.Ship,u=S.pos.clone().normalize(),f=new __ef.V3(0,0,1).cross(u).normalize().addScaledVector(u,-.35).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.throttle=.2;S.snapCamera();return 1})()"); await steps(3)
c=await pg.context.new_cdp_session(pg)
async def mid(i): return await ef(f"(()=>{{const r=document.getElementById('{i}').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2,r.left,r.top,r.right,r.bottom]}})()")
b=await mid('bBlast'); s=await mid('stick')
R={i:(await mid(i))[2:] for i in ('bBlast','bFire','boost','thr','stick','auto','bWorld','bView')}
for i in R:
    for j in R:
        if i<j and R[i][0]<R[j][2] and R[j][0]<R[i][2] and R[i][1]<R[j][3] and R[j][1]<R[i][3]: print('OVERLAP',i,j,R[i],R[j])
await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':s[0]+18,'y':s[1],'id':1}]})
await c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':s[0]+18,'y':s[1],'id':1},{'x':b[0],'y':b[1],'id':2}]})
await steps(45,1/30); print('both held: bolts',await ef("__ef.Blasters.debug.bolts.length"),'stick',await ef("+__ef.Ship.stick.x.toFixed(2)"),'holes',await ef("__ef.Deform.list.length")); await shot('bb0')
await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[{'x':s[0]+18,'y':s[1],'id':1}]}); await steps(60,1/30); print('let go: bolts',await ef("__ef.Blasters.debug.bolts.length"),'stick still',await ef("+__ef.Ship.stick.x.toFixed(2)"))
await c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
await ef("document.getElementById('bView').click()"); await steps(3); await pg.keyboard.down('e'); await steps(20,1/30); await shot('bb1'); print('E held: bolts',await ef("__ef.Blasters.debug.bolts.length")); await pg.keyboard.up('e'); await steps(60,1/30); print('E up: bolts',await ef("__ef.Blasters.debug.bolts.length"),'holes',await ef("__ef.Deform.list.length"))
await ef("document.getElementById('bView').click()"); await ef("(__ef.WORLDS[0].end.rebuild(),1)"); await steps(5); await pg.keyboard.down('e'); await steps(50,1/30); print('after Rebuild: holes',await ef("[__ef.Deform.list.length,__ef.WORLDS[0].end.blast.count]"))
await ef("(__ef.place(20,-60,300),__ef.go('jump',__ef.WORLDS[1]),1)")
for k in range(80):
    await steps(5,1/20); await pg.wait_for_timeout(40)
    if await ef("__ef.Jump.phase=='charge'"): break
await steps(5,1/30); print('charging: bolts',await ef("__ef.Blasters.debug.bolts.length"),'mark hidden',await ef("document.getElementById('aim').hidden")); await pg.keyboard.up('e')
