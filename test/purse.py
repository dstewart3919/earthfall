import json
# how the work of a low flight is spread over the frames (budget.js): from the start screen, straight away
await steps(1); await ef("window.__efPace=true")
await ef("(__ef.place(41.2,-75.4,0.6),__ef.Ship.landed=false,__ef.Ship.throttle=1,1)")
L=[]; 
for k in range(500): L.append(json.loads(await ef("(__ef.Ship.boost=true,__ef.step(1,1/60),__ef.render(),JSON.stringify(__ef.Budget.spent))"))); await pg.wait_for_timeout(6)
P={'ground':1.5,'sink':2,'dig':1,'tile':2,'sea':3,'layer':5,'strip':5,'mips':8,'shader':10}
c=[sum(P[k]*v for k,v in l.items()) for l in L]; import collections
print('PURSE frames with work',sum(x>0 for x in c),'over 10:',sum(x>10 for x in c),'most',max(c),'total',{k:sum(l.get(k,0) for l in L) for k in P},await ef("__ef.Budget.line()"))
