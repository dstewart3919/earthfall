# no weapon may fill the screen with light: fires each one and measures, ten times a second, how much of the picture is near white. WI = world
import os
exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
WI=int(os.environ.get('WI','0')); WS=os.environ.get('WS','laser,powerful,mega,cryo,arc,warhead,cluster,barrage,plasma,antimatter,ion,drill,cracker,dread,wing,star,blackhole,slice').split(',')
await strike(WI); await ef("__ef.warm.then(()=>1)")
M="""(()=>{__ef.render();const g=__ef.renderer.getContext(),W=g.drawingBufferWidth,H=g.drawingBufferHeight,b=new Uint8Array(W*H*4);g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,b);let w=0,s=0,n=0;for(let i=0;i<b.length;i+=52){n++;const m=(b[i]+b[i+1]+b[i+2])/3;s+=m;if(m>225)w++}return [w/n,s/n]})()"""
for w in WS:
    await rebuild(); await view('over',20,-100); a=await ef(M); top=[0,0,0]; await pick(w)
    if w in HOLDS: await pg.mouse.move(195,422); await pg.mouse.down()
    elif w=='slice': continue
    else: await fire(w,20,-100)
    for k in range(38):
        await steps(3,1/30); m=await ef(M)
        if m[0]>top[0]: top=[m[0],m[1],(k+1)/10]
    if w in HOLDS: await pg.mouse.up(); await steps(1,1/30)
    print(f"{w:11s} near white before {a[0]*100:4.1f}%  most {top[0]*100:4.1f}% at {top[2]} s  brightness {a[1]:.0f} -> {top[1]:.0f}")
