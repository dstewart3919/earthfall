# blaster holes on the wet sand, and the sea running into them. OUT=prefix
import os,json
exec(open('test/shore.py').read().split("for n in (os")[0].replace('await','pass #')) if False else None
await ef("__ef.warm.then(()=>1)"); await steps(3); await ef("new Promise(r=>setTimeout(()=>r(1),2500))")
await ef("(()=>{const s=document.createElement('style');s.textContent='body *:not(canvas):not(:has(canvas)){visibility:hidden!important}';document.head.append(s);return 1})()")
la,lo,hd=27.6,-80.45,90
await ef(f"(()=>{{const W=__ef.WORLDS[0],a=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((a-({lo})-32)%360)+360)%360)/360;return 1}})()"); await steps(2)
at=json.loads(await ef(f"""(()=>{{const W=__ef.WORLDS[0],g=W.ground,V=__ef.V3,la={la}/57.29578,lo={lo}/57.29578,h={hd}/57.29578;let u=new V(Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la));const e=new V(0,0,1).cross(u).normalize(),no=u.clone().cross(e),f=no.multiplyScalar(Math.cos(h)).addScaledVector(e,Math.sin(h));let s=0;const at=q=>u.clone().addScaledVector(f,q/6371).normalize();if(!g.isSea(u))while(s<150&&!g.isSea(at(s)))s+=.05;for(let i=0;i<12;i++)s-=g.isSea(at(s))?.05/2**i:-.05/2**i;const q=k=>{{const p=at(s+k);return [Math.asin(p.z)*57.29578,Math.atan2(p.y,p.x)*57.29578]}};return JSON.stringify([q(-0.28),[at(s-0.012).toArray(),at(s-0.03).toArray()]])}})()"""))
await ef(f"""(()=>{{__ef.place({at[0][0]},{at[0][1]},0.13,__ef.WORLDS[0]);const S=__ef.Ship,W=__ef.WORLDS[0];S.landed=false;S.speed=0;S.throttle=0;const u=S.pos.clone().sub(W.C).normalize(),e=new __ef.V3(0,0,1).cross(u).normalize(),f=e.addScaledVector(u,-0.42).normalize();__ef.face(S.pos.clone().addScaledVector(f,900));S.landed=false;S.speed=0;S.snapCamera();return 1}})()"""); await steps(2)
await steps(50,1/30); await ef("new Promise(r=>{let n=0;const f=()=>{const S=__ef.WORLDS[0].Surf;if(!S||S.U.tWa.value||n++>40)r(1);else{__ef.step(8,1/30);setTimeout(f,200)}};f()})"); await steps(20,1/30); await ef("(__ef.settle(),1)"); await ef("new Promise(r=>setTimeout(()=>r(1),1500))"); await steps(150,1/30); O=os.environ.get('OUT','')
await shot('dg_'+O+'0')
await ef(f"""(()=>{{const W=__ef.WORLDS[0],F=W.ground.Fields;let n=0;for(const p of {json.dumps(at[1])}){{const d=new __ef.V3(...p);for(let i=0;i<2;i++){{F.crater(F.square(d,0.016),0.016,0.5,1);n++}}}}return n}})()""")
for i,k in enumerate((30,90,150,300)):
    await steps(k,1/30); await ef("new Promise(r=>setTimeout(()=>r(1),500))"); await steps(1,1/30); await shot(f'dg_{O}{i+1}')
print(await ef("(()=>{const S=__ef.WORLDS[0].Surf.window,F=__ef.WORLDS[0].ground.Fields;return JSON.stringify([S.on,S.any,S.fade,F.list.length,F.spots.length,F.version,S.dug])})()"))
