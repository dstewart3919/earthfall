import json, os
# which texture is being sent to the graphics card again and again? Stepped clock, so it is quick
await ef("__ef.warm.then(()=>1)")
print(await ef("(__ef.place(%s,%s,%s),__ef.Ship.landed=false,__ef.Ship.throttle=%s,1)"%(os.environ.get('LAT','40.7'),os.environ.get('LON','-74'),os.environ.get('ALT','6'),os.environ.get('THR','1'))))
await steps(30); await ef("__ef.settle&&__ef.settle()"); await steps(10)
await ef(r"""(()=>{const gl=__ef.renderer.getContext();window.UP=[];window.FR=0;
for(const k of ['texSubImage2D','texImage2D']){const o=gl[k].bind(gl);gl[k]=function(){const a=arguments,s=a[a.length-1];let w,h,kind;if(a.length>=9){w=a[k==='texImage2D'?3:4];h=a[k==='texImage2D'?4:5];kind=s?s.constructor.name:'null'}else{w=s.width;h=s.height;kind=s.constructor.name}if(w*h>=4096){let nm='?';__ef.renderer.info;const seen=new Set();const look=(o)=>{if(o.material)for(const m of [].concat(o.material)){const U=m.uniforms||{};for(const n in U){const v=U[n].value;if(v&&v.isTexture&&v.image&&(v.image===s||v.image.data===s))nm=n}}};__ef.scene&&__ef.scene.traverse(look);__ef.world&&__ef.world.traverse(look);UP.push([FR,k,kind,w,h,nm])}return o.apply(null,arguments)}}
const og=gl.generateMipmap.bind(gl);gl.generateMipmap=function(){UP.push([FR,'mip']);return og.apply(null,arguments)};return 1})()""")
for i in range(int(os.environ.get('N','90'))):
    await ef(f"(window.FR={i},1)"); await steps(1)
U=json.loads(await ef("JSON.stringify(UP)")); agg={}
for u in U: k=tuple(u[1:]); agg.setdefault(k,[]).append(u[0])
for k,v in sorted(agg.items(),key=lambda x:-len(x[1])): print(len(v),'x',k,'frames',v[:14])
print('alt',await ef("__ef.Ship.alt"),'scene?',await ef("[!!__ef.scene,!!__ef.world]"))
