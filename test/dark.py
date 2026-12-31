# debugging: why is the land dark from 2500 km
await ef("__ef.warm.then(()=>1)"); await steps(3)
print(await ef("""(()=>{const S=__ef.Ship,W=__ef.WORLDS[0];__ef.place(40.9,-74.05,2500,W);S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),n=u.clone().cross(e),f=n.multiplyScalar(.8).addScaledVector(e,-.6).addScaledVector(u,-2.5).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.snapCamera();return JSON.stringify({sun:W.Terrain&&W.Terrain.U&&W.Terrain.U.uSun.value.toArray(),u:u.toArray()})})()"""))
await steps(40,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),900))"); await steps(5,1/30); await shot('dk_0')
print(await ef("""(()=>{const T=__ef.WORLDS[0].ground||__ef.WORLDS[0].terrain;const U=T.U;const o={};for(const k in U){const v=U[k].value;if(typeof v==='number')o[k]=+v.toFixed(4);else if(v&&v.toArray&&!v.isMatrix4)o[k]=v.toArray().map(x=>+x.toFixed(4)).join(',')}return JSON.stringify(o)})()"""))
await ef("(()=>{const T=__ef.WORLDS[0].ground;T.U.uShC.value.w=0;return 1})()"); await shot('dk_1')
await ef("(()=>{const T=__ef.WORLDS[0].ground;T.U.uSun.value.negate();return 1})()"); await shot('dk_2')
