import numpy as np
from PIL import Image
await ef('__ef.warm.then(()=>1)'); await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*2.6"); await steps(3); await ef("__ef.state.integ=.0001"); await ef("__ef.WORLDS[0].end.impactAt(__ef.WORLDS[0].eye.clone().normalize(),300,1)")
for k in range(90):
    await steps(8,1/30); await pg.wait_for_timeout(25)
    if await ef("__ef.state.phase")=='gone': break
SW="""(full=>{let q=0,f=0;for(const m of __ef.WORLDS[0].end.group.children){if(!m.userData||!m.userData.P)continue;if(full){m._o=m._o||m.onBeforeRender;m.onBeforeRender=function(){m._o.call(this);this.material=window.CM}}else if(m._o){m.onBeforeRender=m._o;m._o=null}if(m.material.fragmentShader.includes('uGone>0.0){ float k'))f++;else q++}return [q,f]})"""
for i,n in enumerate((30,60,120,200)):
    await steps(n,1/30); await ef("__ef.render()"); await ef("__ef.render()"); print(await ef(SW+"(false)")); await shot('v%da'%i)
    await ef("(()=>{const m=__ef.WORLDS[0].end.group.children.find(m=>m.userData&&m.userData.P);const s=__ef.WORLDS[0].end.fullMat;window.CM=s})()"); await ef(SW+"(true)"); await ef("__ef.render()"); await ef("__ef.render()"); await shot('v%db'%i); await ef(SW+"(false)")
    a,b=[np.asarray(Image.open(f'/home/claude/ef/shots/v{i}{c}.png').convert('RGB')).astype(int) for c in 'ab']; d=np.abs(a-b).max(2); print(i,'mean',round(float(d.mean()),2),'over 24:',round(float((d>24).mean()*100),2),'%')
