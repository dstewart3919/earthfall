from PIL import Image
D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*3.0"); await steps(5)
await ef(W+".comet("+D+"(30,-95))"); await steps(260,1/30); await shot('i1')
await ef("__ef.state.integ=0.0004"); await ef(W+".meteor("+D+"(-10,-60))")
while (await ef('__ef.state.phase'))=='alive': await steps(5,1/30)
await steps(90,1/30); await shot('i2'); await steps(60,1/30); await shot('i3')
while (await ef('__ef.state.phase'))!='gone': await steps(3,1/30)
await steps(70,1/30); await shot('i4')
t=2
for n,to in [('i5',14),('i6',26),('i7',36)]:
    while t<to: await steps(30,1/30); t+=1
    await shot(n)
for n in ['i4','i5']:
    im=Image.open(f'/home/claude/ef/shots/{n}.png').convert('L'); px=sorted(im.crop((0,130,390,720)).resize((39,59)).getdata()); print(n,'darkest tenth',px[len(px)//10],'median',px[len(px)//2])
T="(function(){const g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4);const t=performance.now();for(let i=0;i<4;i++){__ef.render();g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,p)}return Math.round((performance.now()-t)/4)})()"
await ef(T); print('frame',await ef(T))
await ef("document.getElementById('bRebuild').click()"); await steps(20,1/30); await ef('__ef.settle()')
await ef("__ef.setMode('flight')"); await ef("__ef.place(39.0,-98,14)"); await ef("__ef.face("+D+"(40.6,-98).multiplyScalar(6360))"); await steps(4); await ef('__ef.settle()')
await ef("__ef.fire('asteroid',"+D+"(41.5,-98))"); await steps(170,1/30); await ef('__ef.settle()'); await steps(2); await shot('i8')
