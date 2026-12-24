await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(20); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
D="__ef.WORLDS[10].eye.clone().normalize()"; W="__ef.WORLDS[10].end.Weapons"; Z="new __ef.V3(0,0,1)"
await ef(f"{W}.antimatter({D}.applyAxisAngle({Z},-.9))&&0"); await ef(f"{W}.moon({D}.applyAxisAngle({Z},.35))&&0")
last=0
for n,t in [('l0',2.4),('l1',3.4),('l2',5),('l3',7.5),('l4',10),('l5',20)]: await steps(round((t-last)*30),1/30); last=t; await shot(n); print(n,await ef("(()=>{const d=__ef.Star.debug.splash,m=d.mesh;return [d.live,m.visible,m.geometry.instanceCount,...m.geometry.attributes.aP.array.slice(0,4),m.layers.mask,__ef.WORLDS[10].eye.length()]})()"))
for i in range(60): await ef(f"window.LD={D}.applyAxisAngle({Z},{-.4+i*.012});__ef.WORLDS[10].state.phase=='alive'&&{W}.laser(LD,1/30,null,'mega')&&0"); await steps(1,1/30)
await shot('l6'); await steps(60,1/30); await ef("__ef.WORLDS[10].state.integ=.5"); await steps(300,1/30); await shot('l7'); await ef("__ef.WORLDS[10].state.integ=.12"); await steps(300,1/30); await shot('l8'); await steps(45,1/30); await shot('l9'); await ef("__ef.WORLDS[10].end.rebuild()"); await steps(60,1/30); await shot('la')
