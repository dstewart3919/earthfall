# the ship's engines: idle, cruise, boost, from the side, in space, at night and parked
import json
await steps(5); await shot('g0')
await ef('__ef.place(40,-74,3)'); await steps(60); await ef('__ef.settle()'); await shot('g1')
await ef('__ef.Ship.throttle=1'); await steps(60); await shot('g2')
await ef('__ef.Ship.boost=true'); await steps(60); await shot('g3')
await ef('__ef.place(30,-60,500)'); await ef('__ef.Ship.throttle=1;__ef.Ship.boost=false'); await steps(40); await ef('__ef.settle()'); await shot('g4')
await ef('__ef.place(20,100,30)'); await steps(40); await ef('__ef.settle()'); await shot('g5'); print(await ef('__ef.Ship.burn'))
