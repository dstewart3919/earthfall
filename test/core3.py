from PIL import Image
import os
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-0.4; __ef.Destroy.orbit.pitch=0.3; __ef.Destroy.orbit.dist=6371*3.2"); await steps(5)
await ef("__ef.Destroy.blowUp()"); await steps(10)
out=[]
for i in range(36):
    await steps(6,1/30); await shot('z')
    im=Image.open('/home/claude/ef/shots/z.png').convert('L').resize((8,16)); px=list(im.getdata()); out.append(f"{(i+1)*0.2:.1f}:{sum(px)//len(px)}")
print(' '.join(out))
