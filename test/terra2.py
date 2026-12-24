# the made-over worlds from the ground
async def see(n): await pg.wait_for_timeout(200); await ef('__ef.settle()'); await steps(1,1/60); await shot(n)
async def at(w,lat,lon,alt,hd,n,pitch=-0.08):
    await ef(f"__ef.place({lat},{lon},{alt},__ef.WORLDS[{w}])"); await ef(f"(()=>{{const e=__ef,W=e.WORLDS[{w}],u=e.Ship.pos.clone().sub(W.C).normalize(),n=new e.V3(0,0,1).addScaledVector(u,-u.z).normalize().applyAxisAngle(u,{hd});e.face(e.Ship.pos.clone().addScaledVector(n,100).addScaledVector(u,100*{pitch}))}})()"); await steps(2); await see(n)
async def grow(s):
    for k in range(int(s*2)): await steps(15,1/30); await pg.wait_for_timeout(60)
await steps(3)
for i,p in [(2,'live'),(1,'live')]:
    await ef(f"__ef.raise({i})"); await ef("__ef.setMode('strike')"); await ef(f"__ef.look(__ef.WORLDS[{i}])"); await steps(3); await ef(f"__ef.Terra.make(__ef.WORLDS[{i}],'{p}')"); await grow(16)
# places by the shore, in sunlight
P="""(i)=>{const W=__ef.WORLDS[i],s=W.sun,g=W.ground;let best=null,bd=9;for(let k=0;k<9000;k++){const z=1-2*(k+.5)/9000,r=Math.sqrt(1-z*z),a=k*2.399963,x=Math.cos(a)*r,y=Math.sin(a)*r;const d=x*s.x+y*s.y+z*s.z;if(d<.35||d>.8||Math.abs(z)>.6)continue;const h=g.natural(x,y,z)-g.sea;if(h>0&&h<bd){bd=h;best=[Math.asin(z)*57.2958,Math.atan2(y,x)*57.2958,h]}}return best}"""
for i in (2,1):
    p=await ef(f"({P})({i})"); print(i,p)
    await ef("__ef.setMode('flight')"); await at(i,p[0],p[1],1.2 if i==2 else 0.8,2.0,'g%d'%(i*2)); await at(i,p[0],p[1],25,0.5,'g%d'%(i*2+1),-0.35)
await ef("__ef.Terra.make(__ef.WORLDS[0],'freeze')"); await at(0,40.6,-73.6,1.5,-1.2,'g0'); await grow(14); await at(0,40.6,-73.6,1.5,-1.2,'g1'); await at(0,40.6,-73.6,0.05,-1.2,'g6'); await ef("__ef.Terra.make(__ef.WORLDS[0],'undo')"); await ef("__ef.Terra.make(__ef.WORLDS[0],'drown')"); await grow(16); await at(0,41.5,-74.2,3,0.2,'g7'); await at(0,20,-90,9000,0,'g8',-1.5)
