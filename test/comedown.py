# straight down by hand on full boost from space: how long the last kilometres take, and how fast it meets the sea
import os
await steps(3); await ef("__ef.warm.then(()=>1)")
for w,h,sl,dn in [(0,6000,1,1),(0,6000,2.1,1),(0,400,2.1,.5),(0,12,1,0),(2,3000,2,1),(5,9000,2,1)]:
    r=await ef(f"""(async()=>{{const W=__ef.WORLDS[{w}],S=__ef.Ship,V=__ef.THREE.Vector3,F=__ef.Feel;if(W.raise)await W.raise();const d=new V(Math.cos(.5)*Math.cos(-.9),Math.cos(.5)*Math.sin(-.9),Math.sin(.5));
    S.pos.copy(W.outw(d.clone())).multiplyScalar(({h})*1+W.R).add(W.C);S.at=W;S.auto=null;S.landed=false;S.sub=false;S.heat=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();
    __ef.face(S.pos.clone().addScaledVector(p,-1000*{dn}).addScaledVector(E,1000*(1-{dn})));S.snapCamera();S.throttle=1;S.boost=true;S.speed=S.vmax({h})*3*{sl};
    let t=0,out=[],m={{}},hm=0,top=0;const lv=[1000,100,50,10,1,.05];while(t<90){{if(F&&F.sling!==undefined)F.sling={sl};__ef.step(1,1/60);t+=1/60;top=Math.max(top,S.speed);hm=Math.max(hm,S.heat);for(const l of lv)if(!m[l]&&S.alt<l){{m[l]=1;out.push(l+'km@'+t.toFixed(1)+'s v'+S.speed.toFixed(2))}}if(S.alt<.05||S.sub||S.under)break}}
    S.boost=false;S.throttle=0;return W.title+' from {h} sling {sl} down {dn}: '+out.join(' | ')+' end '+t.toFixed(1)+' v'+S.speed.toFixed(2)+' alt '+S.alt.toFixed(2)+' heat '+hm.toFixed(2)}})()"""); print(r,flush=True)
