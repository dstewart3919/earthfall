D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*2.6"); await steps(5)
await ef(W+".warhead("+D+"(42,-105))"); await ef(W+".barrage("+D+"(35,-95))"); await steps(260,1/30); await ef('__ef.settle()'); await steps(3); await shot('h1')
await ef("__ef.Destroy.orbit.dist=6371*1.5"); await steps(3); await ef('__ef.settle()'); await steps(3); await shot('h2')
await ef("__ef.setMode('flight')"); await ef("__ef.place(36,-100,40)"); await ef("__ef.face("+D+"(40,-95).multiplyScalar(6300))"); await steps(4); await ef('__ef.settle()'); await steps(3); await shot('h3')
await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*2.8"); await ef("__ef.Destroy.blowUp()"); await steps(80,1/30); await shot('h4')
from PIL import Image
await ef("document.getElementById('bRebuild').click()"); await steps(20,1/30); await ef(W+".antimatter("+D+"(35,-95))")
async def lum(n):
    o=[]
    for i in range(n):
        await steps(5,1/30); await shot('z'); im=Image.open('/home/claude/ef/shots/z.png').convert('L').crop((0,200,390,720)).resize((26,34)); px=sorted(im.getdata()); o.append(px[len(px)//10])
    return o
print('antimatter darkest-tenth',await lum(14)); await ef("__ef.Destroy.blowUp()"); print('burst darkest-tenth',await lum(4)); await shot('h5'); print(await lum(16))
