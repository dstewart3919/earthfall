import re
# from the Earth's ground; from the ship beside the sun; another star
await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
await ef("__ef.face(__ef.Star&&__ef.WORLDS[10].C)"); await steps(3); await ef("__ef.settle()"); await shot('q0')
await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(300,1/30); await ef("__ef.face(__ef.WORLDS[10].C)"); await steps(2); await shot('q1'); await steps(180,1/30); await ef("__ef.face(__ef.WORLDS[10].C)"); await steps(1); await shot('q2'); await steps(150,1/30); await shot('q3')
await ef("__ef.WORLDS[10].end.rebuild()"); await steps(40,1/30)
await ef("__ef.landfall(__ef.WORLDS[10])"); await steps(20,1/30); await shot('q4'); await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(240,1/30); await shot('q5'); await steps(150,1/30); await shot('q6'); await steps(120,1/30); await shot('q7')
await ef("__ef.WORLDS[10].end.rebuild()"); await steps(40,1/30)
for name,s in [('Betelgeuse','qa')]:
    print(name, await ef(f"__ef.visit('{name}','star')")); await steps(20,1/30); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(20,1/30); await ef("__ef.WORLDS[10].end.Weapons.throwstar()&&0"); await steps(330,1/30); await shot(s); await steps(200,1/30); await shot(s[0]+chr(ord(s[1])+1)); await ef("__ef.WORLDS[10].end.rebuild()"); await steps(5)
