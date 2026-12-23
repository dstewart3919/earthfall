await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[1]); __ef.WORLDS[1].end.orbit.dist=6371*1.9; __ef.WORLDS[1].end.orbit.yaw+=0.8"); await steps(4)
await ef("__ef.fire('asteroid',__ef.WORLDS[1].eye.clone().normalize())"); await steps(420); await ef('__ef.settle()'); await steps(2); await shot('l7')
print('moon lava',await ef('__ef.WORLDS[1].Lava.wins.length'),'earth',await ef('__ef.WORLDS[0].Lava.wins.length'))
await ef("document.getElementById('bRebuild').click()"); await steps(3); print('after rebuild',await ef('__ef.WORLDS[1].Lava.wins.length'),await ef('__ef.WORLDS[1].Deform.list.length'))
