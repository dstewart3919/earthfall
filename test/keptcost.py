# where the time of a kept pixel goes: the ground drawn with parts of it left out
import json
AB=open('test/_ab.js').read()
await steps(3); await ef("__ef.warm.then(()=>1)")
for n,la,lo,h,dip,az in [('alps',46.4,8.0,4.5,0.2,60),('low',44,-93,0.08,0.05,30)]:
    await ef(f"""(()=>{{const W=__ef.WORLDS[0],V=__ef.THREE.Vector3,s=Math.atan2(W.sun.y,W.sun.x)*57.2958;__ef.Clock.t+=((((s-({lo})-45)%360)+360)%360)/360;__ef.place({la},{lo},{h});const S=__ef.Ship;S.landed=false;S.speed=0;S.throttle=0;const p=S.pos.clone().sub(W.C).normalize(),N=W.outw(new V(0,0,1)),E=N.clone().cross(p).normalize(),no=p.clone().cross(E),b={az}/57.3;__ef.face(S.pos.clone().addScaledVector(no.multiplyScalar(Math.cos(b)).addScaledVector(E,Math.sin(b)).addScaledVector(p,{-dip}).normalize(),900));S.snapCamera();return 1}})()""")
    await steps(6); await ef("__ef.settle()"); await steps(2)
    for k in range(130): await ef("(__ef.render(),1)")
    for q in [["kept pixels black at once",["gRv=true;\n}","gRv=true;\n gl_FragColor=vec4(0.0,1.0,0.0,1.0); gStop=true;\n}"],["bool gRv=false;","bool gRv=false, gStop=false;"],["re:  gl_FragColor=vec4\\(shadeGround","if(gStop) return; gl_FragColor=vec4(shadeGround"]],
              ["one tap",["re:float n=clamp\\(floor\\(M","float n=1.0+0.0*clamp(floor(M"]],
              ["no blend",["smoothstep(0.25,0.75,l-float(i))","step(0.5,l-float(i))"]],
              ["no shadow",["re:gShade\\*=landShade\\([^;]*;","gShade*=1.0;"]],
              ["no lookup at all: live",["re:rvLook\\(vec2[^;]*;",";"]],
              ["ground black",["re:  gl_FragColor=vec4\\(shadeGround","gl_FragColor=vec4(0.0); return; gl_FragColor=vec4(shadeGround"]]]:
        try: print(n,q[0],await ef(f"{AB}({json.dumps(q[1:])},5)"),flush=True)
        except Exception as e: print(q[0],str(e)[:200])
