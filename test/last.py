await steps(3); await ef("__ef.warm||0"); await pg.wait_for_timeout(500); await ef("__ef.raise(1)"); await ef("__ef.place(5,-60,3000)"); await ef("document.getElementById('tip').style.display='none'")
await ef("(()=>{const D=Math.PI/180,ra=17.76,dec=-29;const d=new __ef.V3(Math.cos(dec*D)*Math.cos(ra*15*D),Math.cos(dec*D)*Math.sin(ra*15*D),Math.sin(dec*D)).applyAxisAngle(new __ef.V3(0,0,1),__ef.Clock.skyAngle);__ef.face(d.multiplyScalar(1e9))})()"); await steps(8); 
for i in range(5): await steps(1); await ef("__ef.render()"); await pg.wait_for_timeout(100)
await shot('l0')
await ef("__ef.raise(12)"); await ef("__ef.Ship.arrive(__ef.WORLDS[12],'belt')"); await steps(200,1/30); await shot('l1')
await ef("__ef.landfall(__ef.WORLDS[0])"); await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.dist=6371*6"); await steps(10); await ef("__ef.settle()"); await shot('l2')
