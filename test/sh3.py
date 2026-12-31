await steps(3); await ef("document.querySelectorAll('body>div').forEach(e=>e.style.visibility='hidden')"); await ef("(__ef.state.sharp=true,1)")
for i,(la,lo,alt) in enumerate(((36,-112,600),(45.9,7,150),(30,31,1500))):
    await ef(f"(__ef.place({la},{lo},{alt}),__ef.Ship.snapCamera(),1)")
    for k in range(4): await steps(3,0.001); await ef("__ef.settle()"); await pg.wait_for_timeout(1500)
    await steps(30,0.001); await ef("__ef.settle()"); await steps(2,0.001); await shot('sh3_%d'%i); print(await ef("JSON.stringify(__ef.Sharp&&__ef.Sharp.info)"))
