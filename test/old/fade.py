from PIL import Image, ImageChops
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*1.5"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
H="(function(on){__ef.Destroy.group.children.forEach(m=>{if(!(m.geometry&&m.geometry.type==='SphereGeometry'&&m.geometry.parameters.widthSegments>100)&&!m.isLight)m.visible=on})})(false)"
await steps(32*30,1/30); prev=None; worst=[]; k=0
for i in range(56):
    await steps(15,1/30); await ef(H); await shot('z'); im=Image.open('/home/claude/ef/shots/z.png' ).convert('L').crop((40,240,350,600)).resize((62,72),Image.BOX)
    if prev:
        d=sorted(ImageChops.difference(im,prev).getdata()); worst.append(d[int(len(d)*.98)])
    prev=im
    if i in (4,18,30,42,55): k+=1; await shot('q%d'%k)
print('biggest half-second change (top 2% of core pixels):',max(worst),worst)
