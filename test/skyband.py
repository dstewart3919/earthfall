# the sky over the horizon, level flight: H heights, HA hours from noon; a strip of brightness up the middle shows any step
import os
O=os.environ.get('OUT','bd'); la,lo=[float(x) for x in os.environ.get('AT','40,-60').split(',')]
await steps(3); await ef("__ef.warm.then(()=>1)"); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for h in [float(x) for x in os.environ.get('H','11,23.5').split(',')]:
    for ha in [float(x) for x in os.environ.get('HA','30,85,170').split(',')]:
        r=await ef(f"""(()=>{{const W=__ef.WORLDS[0],S=__ef.Ship,V=__ef.THREE.Vector3;const s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=({os.environ.get('DAY','0')})+((((s-({lo})-({ha}))%360)+360)%360)/360;__ef.place({la},{lo},{h});S.landed=false;S.speed=S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),E=W.outw(new V(0,0,1)).cross(p).normalize();__ef.face(S.pos.clone().addScaledVector(E,1000).addScaledVector(p,{os.environ.get('UP','0')}));S.snapCamera();return 1}})()"""); await steps(int(os.environ.get('ST','8'))); await ef("__ef.settle()")
        for k in range(int(os.environ.get('FR','30'))): await ef("(__ef.render(),1)")
        await shot(f'{O}_{h:g}_{ha:g}'); print(h,ha,flush=True)
for n in range(int(os.environ.get('MORE','0'))):
    await steps(4); await ef("__ef.settle()")
    for k in range(20): await ef("(__ef.render(),1)")
    await shot(f'{O}_more{n}'); print('more',n,await ef("JSON.stringify({t:__ef.Clock.t})"))
if os.environ.get('HIDE'):
    await ef("""(()=>{let o=__ef.WORLDS[0].ground.group;while(o.parent)o=o.parent;window.__L=[];o.traverse(m=>{if(m.visible&&(m.isMesh||m.isPoints)){let p=m,v=true;while(p){v=v&&p.visible;p=p.parent}if(v)__L.push(m)}});return __L.length})()""")
    n=await ef("__L.length"); nm=await ef("JSON.stringify(__L.map((m,i)=>i+':'+(m.name||m.material.name||m.type)+'/'+m.renderOrder))"); print(n)
    for a in [int(x) for x in os.environ['HIDE'].split(',')]:
        print(a,await ef(f"JSON.stringify([__L[{a}].geometry.type,__L[{a}].material.depthTest,__L[{a}].material.uniforms&&Object.keys(__L[{a}].material.uniforms).slice(0,9),__L[{a}].material.uniforms?.uFar?.value,__L[{a}].material.uniforms?.uStorm?.value])"))
        await ef(f"(__L[{a}].layers.disableAll(),1)")
        for k in range(8): await ef("(__ef.render(),1)")
        await shot(f'{O}_hide{a}'); await ef(f"(__L[{a}].layers.enable(0),1)")
if os.environ.get('SUNK'):
    print(await ef("""(()=>{const g=__ef.WORLDS[0].ground;window.__M=[];g.group.traverse(o=>{if(o.isMesh&&o.geometry.attributes.aMo)__M.push(o)});let out={n:__M.length};
    const D=__M.filter(o=>o.visible).map(o=>[o.position.length()|0,o.layers.mask,o.children.length,o.children[0]?o.children[0].visible:0,o.geometry.boundingSphere.radius|0]).sort((a,b)=>b[0]-a[0]);out.near=g.U.uSeaNear.value;out.cs=g.calmSea;out.land=g.U.uLand.value;out.vis=D.length;out.far=D.slice(0,12);const H=__M.filter(o=>!o.visible).map(o=>o.position.length()|0).sort((a,b)=>a-b);out.hid=H.slice(0,20);return JSON.stringify(out)})()"""))
    await ef("(__M.forEach(o=>{o.visible=true;o.frustumCulled=false}),1)")
    for k in range(8): await ef("(__ef.render(),1)")
    await shot(f'{O}_all')
    await ef("(__M.forEach(o=>{o.visible=true;o.layers.mask=1;if(o.children[0])o.children[0].visible=false}),1)")
    for k in range(8): await ef("(__ef.render(),1)")
    await shot(f'{O}_floor')
if os.environ.get('LIMB'):
    print(await ef("""(()=>{let o=__ef.WORLDS[0].ground.group;while(o.parent)o=o.parent;let r=[];window.__LB=[];o.traverse(m=>{if(m.material&&m.material.uniforms&&m.material.uniforms.uFar&&m.material.uniforms.uStorm){__LB.push(m);let p=m,v=true;while(p){v=v&&p.visible;p=p.parent}r.push([v,m.material.depthTest,m.material.uniforms.uFar.value,m.material.uniforms.uK.value,m.renderOrder])}});return JSON.stringify(r)})()"""))
    await ef("(__LB.forEach(m=>m.layers.disableAll()),1)")
    for k in range(12): await ef("(__ef.render(),1)")
    await shot(f'{O}_nolimb')
    await ef("(__LB.forEach(m=>{m.layers.enable(0);}),1)")
    for v in (1,100,300,500,1000):
        await ef(f"(__LB.forEach(m=>m.material.uniforms.uFar.value={v}),window.__keep={v},1)")
        for k in range(8): await ef("(__ef.render(),1)")
        await shot(f'{O}_far{v}'); print(await ef("__LB[0].material.uniforms.uFar.value"))
