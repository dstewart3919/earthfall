D="(function(lat,lon){return new __ef.V3(Math.cos(lat*Math.PI/180)*Math.cos(lon*Math.PI/180),Math.cos(lat*Math.PI/180)*Math.sin(lon*Math.PI/180),Math.sin(lat*Math.PI/180))})"
W="__ef.Destroy.Weapons"
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.Destroy.orbit.yaw=-1.9; __ef.Destroy.orbit.pitch=0.4; __ef.Destroy.orbit.dist=6371*3.2"); await steps(5)
await ef(W+".star("+D+"(40,-110))"); await ef(W+".comet("+D+"(10,-120))"); await ef(W+".barrage("+D+"(25,-85))"); await steps(300,1/30)
await ef("__ef.state.integ=0.0004"); await ef(W+".meteor("+D+"(-10,-60))")
while (await ef('__ef.state.phase'))=='alive': await steps(5,1/30)
await steps(160,1/30); await ef('__ef.settle()'); await steps(1,1/30); await shot('y1')
while (await ef('__ef.state.phase'))!='gone': await steps(1,1/30)
await steps(1,1/30); await shot('y2'); await steps(110,1/30); await shot('y3')
await steps(170,1/30); await ef("__ef.Destroy.orbit.dist=6371*4.2"); await steps(2,1/30); await shot('y4'); await steps(500,1/30); await shot('y5')
await ef("(function(){let h=null,b=1e9;for(let x=-0.35;x<=0.35;x+=0.02)for(let y=-0.4;y<=0.4;y+=0.02){const q=__ef.Destroy.pickPiece(__ef.eye,new __ef.V3(x,y,-1).normalize().applyQuaternion(__ef.camera.quaternion));if(q){const d=q.at.distanceTo(__ef.eye);if(d<b){b=d;h=q}}}window.__h=h})()")
print(await ef("__h?[__h.P.dents.length,Math.round(__h.P.rad),__h.P.w]:null")); await ef("__ef.Destroy.shootPiece(__h,200)"); await steps(39,1/30); await shot('y6'); print(await ef("[__h.P.dents.length,__h.P.w]"))
