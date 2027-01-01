import json
await steps(3); await ef("__ef.warm.then(()=>1)"); await pg.wait_for_timeout(1500); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
i=0
for la,lo in ((12,88),(12,-55),(0,80),(-20,75)):
    await ef(f"(__ef.place({la},{lo},0.3),__ef.Ship.landed=false,__ef.Ship.speed=0,1)"); await steps(20)
    for k in range(20): await ef("(__ef.step(6,1/60),__ef.render(),1)"); await pg.wait_for_timeout(50)
    await ef("__ef.settle()"); await shot(f'ho_{i}'); i+=1
    print('H',await ef("""(()=>{const e=__ef.EARTH||__ef.WORLDS[0],g=e.ground.group,o={n:0,vis:0,l0:0,seaVis:0,both0:0};for(const m of g.children){if(!m.isMesh||!m.geometry.attributes.aH)continue;o.n++;if(!m.visible)continue;o.vis++;const s=m.children[0];if(m.layers.mask===0)o.l0++;if(s&&s.visible)o.seaVis++;if(m.layers.mask===0&&!(s&&s.visible))o.both0++}
    o.sub=e.ground.U.uSub.value;o.near=e.ground.U.uSeaNear.value;o.alt=__ef.Ship.alt;return JSON.stringify(o)})()"""))
