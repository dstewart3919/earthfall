# from the ground: Moon, Mars, a fireball lighting the land, engine wash and light, a rock falling near, the shadow of day and night
import json
await steps(3)
look="(w)=>{const S=__ef.Ship;__ef.face(w.C)}"
await ef("(()=>{const W=__ef.WORLDS,S=__ef.Ship;__ef.face(W[1].C.clone().lerp(W[2].C.clone().setLength(384400),.45))})()"); await steps(2); await ef('__ef.settle()'); await shot('s0')
# night side of the Earth: Moon and Mars up
await ef("__ef.place(12,-32,0.03)"); await ef("(()=>{const W=__ef.WORLDS,S=__ef.Ship;__ef.face(S.pos.clone().add(new __ef.V3(0,0,1).multiplyScalar(50)).add(W[2].C.clone().normalize().multiplyScalar(18)))})()"); await steps(2); await ef('__ef.settle()'); await shot('s1')
await ef("(()=>{const S=__ef.Ship;__ef.Skyfall.fall(S.at,true,S.f.clone())})()"); await steps(56,1/30); await shot('s2'); await steps(26,1/30); await shot('s3'); await steps(40,1/30); await shot('s4')
await ef("__ef.place(40.7812,-73.9665,0.0061);__ef.Ship.landed=true;"); await steps(5); await ef("__ef.Ship.throttle=0.6"); await steps(30,1/30); await ef('__ef.settle()'); await shot('s5'); print(await ef('__ef.Ship.alt'))
await ef("__ef.place(36,-60,0.03)"); await ef("__ef.Ship.throttle=0.2"); await steps(40,1/30); await ef('__ef.settle()'); await shot('s6')
await ef("__ef.place(35,-100,1.2);__ef.Ship.throttle=0;(()=>{const S=__ef.Ship,q=S.pos.clone().addScaledVector(S.f,22);__ef.Destroy.Weapons.meteor(q.clone().normalize(),q.clone().normalize().multiplyScalar(6371+60).addScaledVector(S.r,30))})()"); await steps(50,1/30); await ef('__ef.settle()'); await shot('s7'); await steps(30,1/30); await shot('s8')
