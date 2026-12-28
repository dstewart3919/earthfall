await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')")
for i in (5,2,4,6,3,12,8):
    await ef(f"__ef.WORLDS[{i}].raise()"); await ef(f"__ef.landfall(__ef.WORLDS[{i}],null)"); await steps(50,1/30); await ef("__ef.settle()"); await steps(2); await shot(f'g{i}')
print(await ef("JSON.stringify([__ef.mapInfo,__ef.squashInfo])"))
