await ef("__ef.raise(4)"); await ef("__ef.Ship.arrive(__ef.WORLDS[4])"); await steps(8); await ef('__ef.settle()'); await steps(8); await shot('v0')
await ef("__ef.raise(6)"); await ef("__ef.Ship.arrive(__ef.WORLDS[6],'rings')"); await steps(8); await ef('__ef.settle()'); await steps(8); await shot('v1')
await ef("__ef.raise(2)"); await ef("__ef.place(__ef.WORLDS[2].home?-6:0,-73,30,__ef.WORLDS[2])"); 
await ef("__ef.Ship.arrive(__ef.WORLDS[2])"); await ef("__ef.auto('return')"); await steps(900,1/20); await ef('__ef.settle()'); await steps(4); print(await ef("[__ef.Ship.alt,__ef.Ship.landed,__ef.Ship.speed]")); await shot('v2')
